"""Synthetic decisions against the target MariaDB only. No Graph or file exports."""
import json
import os
import unittest
from concurrent.futures import ThreadPoolExecutor
import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations
from test_processing_decisions import DecisionTests
from test_storage_migration import migration
from app.errors import AccessError
from app.processing_state import attachments, corrections, messages
from app.processing_plan import AttachmentOutcome, ProcessingError, mail_decision
from app.storage_state import operations
from app.storage_plan import digest
from app.schema import audit


@unittest.skipUnless(os.environ.get("INTEGRATION_DB") == "1", "requires isolated target MariaDB")
class ManualDuplicateTests(unittest.TestCase):
    setUp = DecisionTests.setUp
    mail = DecisionTests.mail
    state = DecisionTests.state
    approve = DecisionTests.approve
    close = DecisionTests.close
    retry = DecisionTests.retry

    def hybrid(self, mid="hybrid", reason="hybrid_profile_mismatch", status="unknown"):
        key=self.mail(mid,[("a1","synthetic.pdf",status,None,reason)])
        # A synthetic stored finding with the exact emitted shape, no invented PDF format.
        with self.engine.begin() as c:
            row=c.execute(sa.select(attachments).where(attachments.c.message_key==key)).mappings().one()
            finding=json.loads(row["effective_finding"]);finding.update(method="structure",format=None)
            c.execute(attachments.update().where(attachments.c.message_key==key).values(
                effective_finding=json.dumps(finding),original_finding=json.dumps(finding)))
        return key

    def test_explicit_duplicate_has_audit_no_export_and_separate_mail_completion(self):
        key=self.hybrid();before=self.store.get_attachments(key)[0]
        receipt=self.approve(key,decision="duplicate")
        self.assertEqual(self.queries.unknown()["total"],0)
        self.assertEqual(self.queries.detail(key)["attachments"][0]["status"],"approved")
        revision=self.store.start_corrections(key)
        self.assertEqual(revision,1)
        row=self.store.get_attachments(key)[0]
        self.assertEqual((row["effective_status"],row["category"],row["storage_state"],row["effect_key"]),("duplicate",None,None,None))
        self.assertEqual(row["original_finding"],before["original_finding"])
        self.assertFalse(self.queries.detail(key)["mail_action_confirmed"])
        owned=self.store.claim(key)
        with self.assertRaises(ProcessingError):self.store.begin_storage(key,row["attachment_key"],owned["owner"],revision,"scope","d"*64)
        self.close(key,owned["owner"],revision)
        detail=self.queries.detail(key)
        self.assertEqual((detail["destination"],detail["state"],detail["duplicate_count"]),("unzugeordnet","done",1))
        self.assertIsNone(detail["attachments"][0]["storage_receipt"])
        self.assertEqual(self.queries.stats()["duplicates"],1)
        self.assertEqual(self.queries.list(duplicate=True)["total"],1)
        self.assertEqual(self.approve(key,decision="duplicate",expected_revision=0)["state"],"processed")
        with self.engine.connect() as c:
            self.assertEqual(c.execute(sa.select(sa.func.count()).select_from(operations)).scalar_one(),0)
            actions=c.execute(sa.select(audit.c.action).where(audit.c.changed_fields==json.dumps([receipt["correction_key"]],separators=(",",":")))).scalars().all()
            self.assertEqual(sorted(actions),["attachment_approve","attachment_correction_consume","attachment_correction_result"])

    def test_hybrid_closure_never_grants_export_or_failed_parser_override(self):
        for i,reason in enumerate(("hybrid_profile_mismatch","unsupported_hybrid_version")):
            key=self.hybrid("hybrid"+str(i),reason)
            self.assertEqual(self.queries.detail(key)["attachments"][0]["allowed_decisions"],["ignored","duplicate"])
            for choice in ("PDF","Zahlungsavis","Mahnung"):
                with self.assertRaises(AccessError):self.approve(key,decision=choice)
            self.approve(key,decision="ignored");revision=self.store.start_corrections(key)
            owned=self.store.claim(key);self.close(key,owned["owner"],revision)
            self.assertEqual(self.store.get_message(key)["state"],"done")
        for i,(status,reason) in enumerate((("failed","malformed_pdf"),("unknown","ambiguous_hybrid"),("failed","hybrid_profile_mismatch"))):
            key=self.hybrid("blocked"+str(i),reason,status)
            for choice in ("ignored","duplicate","PDF"):
                with self.assertRaises(AccessError):self.approve(key,decision=choice)

    def test_two_unknowns_keep_the_other_open_and_stored_sibling_unchanged(self):
        key=self.mail(specs=[("a1","one.pdf","unknown",None,"ambiguous_pdf"),("a2","two.pdf","unknown",None,"ambiguous_pdf"),("a3","stored.pdf","recognized","PDF","invoice_fields")])
        rows=self.store.get_attachments(key);first=next(r for r in rows if r["graph_id"]=="a1");stored=next(r for r in rows if r["graph_id"]=="a3")
        self.decisions.approve(first["attachment_key"],request_id="duplicate-one",expected_revision=0,finding_revision=0,finding_key=digest(json.loads(first["effective_finding"])),source_sha256=first["raw_sha256"],decision="duplicate",actor="synthetic-admin")
        self.assertEqual(self.queries.unknown()["total"],1)
        self.assertEqual(self.queries.stats()["unknown_open"],1)
        rev=self.store.start_corrections(key);owned=self.store.claim(key);self.close(key,owned["owner"],rev)
        self.assertEqual(self.store.get_message(key)["state"],"waiting_correction")
        self.assertEqual(next(r for r in self.store.get_attachments(key) if r["graph_id"]=="a3"),stored)

    def test_duplicate_competes_for_same_decision_and_rejects_stale_binding(self):
        key=self.mail()
        for changes in ({"expected_revision":1},{"finding_revision":1},{"source_sha256":"0"*64}):
            with self.assertRaises(AccessError):self.approve(key,decision="duplicate",**changes)
        def save(choice):
            try:return self.approve(key,request_id="request-"+choice,decision=choice)
            except AccessError as e:return e.status
        with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(save,["duplicate","PDF"]))
        self.assertEqual(sum(isinstance(v,dict) for v in results),1);self.assertIn(409,results)

    def test_unfinished_close_and_retained_owner_remain_blocked(self):
        key=self.mail(close=False);owned=self.store.claim(key)
        with self.assertRaises(AccessError):self.approve(key,decision="duplicate")
        self.store.release(key,owned["owner"],0,blocked=True,error="graph_existing_completed_flag")
        self.assertEqual(self.queries.detail(key)["retry_mode"],"resume")
        self.assertEqual(self.queries.detail(key)["attachments"][0]["correction_block"],"mail_completion_pending")
        with self.assertRaises(AccessError):self.approve(key,decision="duplicate")
        self.retry(key);self.decisions.consume_retry(key);owned=self.store.claim(key);self.close(key,owned["owner"],0)
        self.approve(key,decision="duplicate")

    def test_009_constraint_preserves_rows_and_rejects_unknown_decision(self):
        key=self.mail();self.approve(key,decision="ignored")
        with self.engine.begin() as c:
            c.exec_driver_sql("ALTER TABLE processing_corrections DROP CONSTRAINT processing_correction_decision, ADD CONSTRAINT processing_correction_decision CHECK (decision IN ('PDF','Zahlungsavis','Mahnung','ignored'))")
        before=self.state()
        with self.assertRaises(sa.exc.DBAPIError) as rejected:
            with self.engine.begin() as c:c.execute(corrections.update().values(decision="duplicate"))
        self.assertEqual(rejected.exception.orig.args[0],4025)
        self.assertIn("processing_correction_decision",str(rejected.exception.orig))
        with self.engine.begin() as c:
            with Operations.context(MigrationContext.configure(c)):migration("009_manual_duplicate.py").upgrade()
        self.assertEqual(self.state(),before)
        with self.assertRaises(sa.exc.DBAPIError) as rejected:
            with self.engine.begin() as c:c.execute(corrections.update().values(decision="invalid"))
        self.assertEqual(rejected.exception.orig.args[0],4025)
        self.assertIn("processing_correction_decision",str(rejected.exception.orig))
        self.assertEqual(self.state(),before)

    def test_mail_priority_keeps_failed_unknown_and_duplicate_distinct(self):
        duplicate=AttachmentOutcome("duplicate")
        self.assertEqual(mail_decision([duplicate]).destination,"unzugeordnet")
        self.assertEqual(mail_decision([duplicate,AttachmentOutcome("failed")]).destination,"Failed")
        self.assertEqual(mail_decision([duplicate,AttachmentOutcome("unknown")]).state,"waiting_correction")
        self.assertEqual(mail_decision([duplicate,AttachmentOutcome("recognized","E-Rechnung","stored")]).destination,"unzugeordnet")

    def test_owner_effect_archive_and_changed_finding_block_manual_closure(self):
        for i,changes in enumerate(({"owner":"a"*32,"lease_until":self.now[0]+60},{"owner":"a"*32,"lease_until":0},{"created_at":0})):
            key=self.hybrid("guard"+str(i))
            with self.engine.begin() as c:c.execute(messages.update().where(messages.c.message_key==key).values(**changes))
            with self.assertRaises(AccessError):self.approve(key,decision="duplicate")
        key=self.hybrid("effect")
        with self.engine.begin() as c:c.execute(attachments.update().where(attachments.c.message_key==key).values(effect_key="f"*64))
        with self.assertRaises(AccessError):self.approve(key,decision="duplicate")
        key=self.hybrid("stale");self.approve(key,decision="duplicate")
        with self.engine.begin() as c:c.execute(attachments.update().where(attachments.c.message_key==key).values(finding_revision=1))
        with self.assertRaises(ProcessingError):self.store.start_corrections(key)
        self.assertEqual(self.store.get_message(key)["revision"],0)
        self.assertEqual(self.store.get_attachments(key)[0]["effective_status"],"unknown")
