"""Synthetic transport proof: request-local coalescing, fresh post-download source, no cloud."""
import contextlib,hashlib,json,tempfile,time,unittest
from pathlib import Path
from unittest.mock import patch
import httpx
from app.graph import GraphClient,GraphError
from app.preview_worker import ReadOnlyGraph,read_original
from app.processing_plan import message_key
from graph_access_test_support import transport_access
from test_graph import CONFIG,Credential
from test_graph_actions import ActionRemote
from test_graph_mail import message,attachment

PDF=b'%PDF-1.7\nsynthetic preview\n%%EOF\n'
class PreviewReadTests(unittest.TestCase):
    def run_reader(self, *, change=None, format='PDF', data=PDF, cache=True):
        remote=ActionRemote();remote.raw=data
        remote.messages={'m1':message(timestamp='2026-12-01T00:00:00Z')}
        remote.attachments={'m1':[attachment('a1',name='synthetic.pdf',size=len(data))]}
        key=message_key(CONFIG.mailbox,'m1');row=dict(message_key=key,graph_id='a1',source=json.dumps(['a1','synthetic.pdf',len(data),'application/octet-stream',False,'file']),byte_size=len(data),raw_sha256=hashlib.sha256(data).hexdigest(),effective_finding=json.dumps(dict(format=format)),original_finding='{}')
        snapshot=dict(message=dict(message_key=key,graph_id='m1',current_parent='inbox',source_parent='inbox',received_at='2026-12-01T00:00:00+00:00',close_key=None,close_payload=None),selected=row,rows=[row])
        def override(request):
            time.sleep(.002)  # Identical local simulated round-trip cost; never a customer-latency claim.
            if request.url.path.endswith('/$value') and change:
                if change=='parent':remote.messages['m1']['parentFolderId']='elsewhere'
                if change=='manifest':remote.attachments['m1'][0]['name']='changed.pdf'
                if change=='missing':remote.attachments['m1']=[]
                if change=='hash':return httpx.Response(200,content=b'x'*len(data))
            return None
        remote.override=override
        original_class=ReadOnlyGraph
        def factory(client,**kwargs):
            obj=original_class(client,**kwargs)
            if not cache:obj._cache_urls.clear()
            return obj
        previous=tempfile.tempdir
        try:
            with tempfile.TemporaryDirectory() as directory,httpx.Client(transport=httpx.MockTransport(remote),trust_env=False) as http:
                client=GraphClient(CONFIG,Credential(),http,sleep=lambda _:None,**transport_access())
                with patch('app.preview_worker.operator_client',return_value=contextlib.nullcontext(client)),patch('app.preview_worker.ReadOnlyGraph',side_effect=factory):
                    result=read_original(snapshot,directory,'unused','unused')
                self.assertEqual((Path(directory)/'original').read_bytes(),data)
                self.assertTrue(all(call.method=='GET' for call in remote.calls));self.assertFalse(remote.writes)
                return result,len(remote.calls)
        finally:tempfile.tempdir=previous
    def test_request_count_and_measured_synthetic_latency_before_after(self):
        before,n1=self.run_reader(cache=False);after,n2=self.run_reader()
        self.assertEqual((n1,n2),(25,9))
        self.assertEqual(after['diagnostics']['metadata_gets'],8);self.assertEqual(after['diagnostics']['byte_gets'],1)
        print(json.dumps(dict(synthetic_latency_only=True,before=before['diagnostics'],after=after['diagnostics'],get_counts=[n1,n2])))
    def test_no_cache_crosses_requests(self):
        self.assertEqual(self.run_reader()[1],9);self.assertEqual(self.run_reader()[1],9)
    def test_post_download_parent_manifest_and_selected_presence_are_fresh(self):
        for change in ('parent','manifest','missing','hash'):
            with self.subTest(change=change),self.assertRaises(GraphError):self.run_reader(change=change)
    def test_hybrid_is_inline_pdf_but_xml_name_or_magic_never_suffices_alone(self):
        self.assertTrue(self.run_reader(format='ZUGFeRD/Factur-X')[0]['pdf'])
        self.assertFalse(self.run_reader(format='XML',data=b'<Invoice/>')[0]['pdf'])
        self.assertFalse(self.run_reader(format='PDF',data=b'<Invoice/>')[0]['pdf'])
        self.assertFalse(self.run_reader(format='XML')[0]['pdf'])
