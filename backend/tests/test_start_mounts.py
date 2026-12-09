"""Bounded fstab/systemd retry policy. Real CIFS validation remains the existing host contract."""
from contextlib import contextmanager
import json
from pathlib import Path, PurePosixPath
import subprocess
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from test_automation_runtime import host_module
r=host_module('mount_start_runtime','host-runtime.py')

class MountStartTests(unittest.TestCase):
    def run_case(self, *, failures=0, wrong=False, bad_fstab=False, timeout=False, lock=True, code=1, job=False, stale=False, before_job=False):
        calls=[];mounted=set();attempts={};checks=[]
        with tempfile.TemporaryDirectory() as d:
            config=Path(d)/'processing.json';config.write_text(json.dumps(dict(expected_source='//files.example.invalid/importer$')))
            processing=dict(storage_root='/fixture/importer',processing_config=str(config));tls=dict(source_root='/fixture/ssl',expected_source='//tls.example.invalid/ssl$')
            @contextmanager
            def locked(*_):yield lock
            @contextmanager
            def checked(v,*_):checks.append(v);yield SimpleNamespace(check=lambda:None)
            h=SimpleNamespace(profile=lambda *a,**k:processing,protected=lambda p:config if p==str(config) else Path(p),host_lock=locked,CifsBinding=checked)
            sources={'/fixture/importer':'//files.example.invalid/importer$','/fixture/ssl':'//tls.example.invalid/ssl$'}
            def run(args,**kw):
                calls.append(args)
                if args[0].endswith('findmnt'):
                    target=args[args.index('--mountpoint')+1]
                    if '--fstab' not in args and target not in mounted and not wrong:return SimpleNamespace(returncode=1,stdout=b'')
                    row=dict(target=target,source='//wrong/share' if wrong or bad_fstab else sources[target],fstype='cifs')
                    return SimpleNamespace(returncode=0,stdout=json.dumps(dict(filesystems=[row])).encode())
                if args[0].endswith('systemd-escape'):return SimpleNamespace(stdout=(args[-1].strip('/').replace('/','-')+'.mount').encode())
                if args[1]=='show':
                    unit=args[2];n=attempts.get(unit,0)
                    values=dict(Job='7' if job and n or before_job else '',InvocationID=f'{(0 if stale else n):032x}' if n else '',ActiveState='failed' if n else 'inactive',SubState='failed' if n else 'dead',Result='exit-code' if n else 'success',ControlPID='0')
                    return SimpleNamespace(returncode=0,stdout='\n'.join(k+'='+v for k,v in values.items()).encode())
                unit=args[-1];attempts[unit]=attempts.get(unit,0)+1
                if timeout:raise subprocess.TimeoutExpired(args,20)
                if attempts[unit]>failures:mounted.add('/'+unit[:-6].replace('-','/'))
                return SimpleNamespace(returncode=code if attempts[unit]<=failures else 0)
            clock=[0.0]
            with patch.object(r,'system_fstab'),patch.object(r,'tls_profile',return_value=tls),patch.object(r,'Source',side_effect=checked),patch.object(r.subprocess,'run',side_effect=run),patch.object(r.time,'monotonic',side_effect=lambda:clock[0]),patch.object(r.time,'sleep',side_effect=lambda n:clock.__setitem__(0,clock[0]+n)):
                try:r.source_mounts(dict(processing_profile='/protected',tls_profile='/protected'),h,240)
                except Exception:
                    self.calls=calls;self.attempts=attempts;raise
            return calls,attempts,checks
    def test_delayed_dns_recovers_exact_two_targets_and_validates_actual_sources(self):
        calls,attempts,checks=self.run_case(failures=1)
        self.assertEqual(list(attempts.values()),[2,2]);self.assertEqual(len(checks),2)
        starts=[a for a in calls if a[0].endswith('systemctl') and a[1]=='start']
        self.assertEqual({a[-1] for a in starts},{'fixture-importer.mount','fixture-ssl.mount'})
    def test_persistent_failure_has_three_attempts_and_no_second_target(self):
        with self.assertRaisesRegex(ValueError,'host_mount_unavailable'):self.run_case(failures=10)
        self.assertEqual(list(self.attempts.values()),[3])
    def test_wrong_mounted_source_or_fstab_never_remounts(self):
        for kw in (dict(wrong=True),dict(bad_fstab=True)):
            with self.assertRaisesRegex(ValueError,'host_mount_binding_changed'):self.run_case(**kw)
            self.assertFalse(any(a[0].endswith('systemctl') for a in self.calls))
    def test_unknown_systemd_outcome_is_not_replayed(self):
        with self.assertRaisesRegex(ValueError,'host_mount_start_unconfirmed'):self.run_case(timeout=True)
        self.assertEqual(list(self.attempts.values()),[1])
    def test_lifecycle_conflict_has_no_mount_effect(self):
        with self.assertRaisesRegex(ValueError,'host_lifecycle_busy'):self.run_case(lock=False)
        self.assertEqual(self.calls,[])

    def test_signal_unknown_job_and_stale_invocation_never_repeat(self):
        for options in (dict(code=-9),dict(code=2),dict(job=True),dict(stale=True)):
            with self.assertRaisesRegex(ValueError,'host_mount_start_unconfirmed'):
                self.run_case(failures=10,**options)
            self.assertEqual(list(self.attempts.values()),[1])
        with self.assertRaisesRegex(ValueError,'host_mount_start_unconfirmed'):
            self.run_case(before_job=True)
        self.assertEqual(self.attempts,{})

    def test_public_fstab_0644_and_untrusted_path_components(self):
        values={}
        class LinuxPath(PurePosixPath):
            def lstat(self):
                return values.get(str(self),SimpleNamespace(st_uid=0,st_mode=stat.S_IFREG|0o644 if str(self)=='/etc/fstab' else stat.S_IFDIR|0o755,st_size=100))
        with patch.object(r,'Path',LinuxPath):
            self.assertEqual(str(r.system_fstab()),'/etc/fstab')
            for path,uid,mode in (('/etc/fstab',1,stat.S_IFREG|0o644),('/etc/fstab',0,stat.S_IFREG|0o664),('/etc/fstab',0,stat.S_IFREG|0o646),('/etc/fstab',0,stat.S_IFLNK|0o777),('/etc',0,stat.S_IFLNK|0o755),('/etc',0,stat.S_IFDIR|0o775)):
                values[path]=SimpleNamespace(st_uid=uid,st_mode=mode,st_size=100)
                with self.assertRaisesRegex(ValueError,'host_fstab_untrusted'):r.system_fstab()
                values.clear()

    def test_real_show_empty_job_distinguishes_initial_and_terminal_state(self):
        initial=b'ActiveState=inactive\nSubState=dead\nJob=\nInvocationID=\nControlPID=0\nResult=success\n'
        terminal=b'ActiveState=failed\nSubState=failed\nJob=\nInvocationID=11111111111111111111111111111111\nControlPID=0\nResult=exit-code\n'
        for raw,invocation in ((initial,''),(terminal,'1'*32)):
            with patch.object(r.subprocess,'run',return_value=SimpleNamespace(returncode=0,stdout=raw)):
                self.assertEqual(r.mount_unit_state('fixture.mount',r.time.monotonic()+10)['InvocationID'],invocation)
        for raw in (initial.replace(b'Job=\n',b''),initial+b'Job=\n',initial.replace(b'Job=\n',b'Job=7 /org/freedesktop/systemd1/job/7\n'),initial.replace(b'Job=\n',b'Job=0\n'),initial.replace(b'SubState=dead',b'SubState=mounting'),terminal.replace(b'InvocationID=' + b'1'*32,b'InvocationID='),terminal.replace(b'ControlPID=0',b'ControlPID=42'),initial+b'unparsed line\n'):
            with patch.object(r.subprocess,'run',return_value=SimpleNamespace(returncode=0,stdout=raw)):
                with self.assertRaisesRegex(ValueError,'host_mount_start_unconfirmed'):
                    r.mount_unit_state('fixture.mount',r.time.monotonic()+10)
