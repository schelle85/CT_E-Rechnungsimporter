import test from "node:test";
import assert from "node:assert/strict";
import { correctionBlockHint, attachmentNextStep, dialogActionHint } from "../src/processGuidance.ts";
import { queuePending, readPending, receiptMatches } from "../src/pending-intents.ts";
import { createHash } from "node:crypto";

test("explicit protected closure guidance never recommends invoice export",()=>{
  const finding={status:"unknown",reason:"hybrid_profile_mismatch"};
  assert.match(attachmentNextStep(finding,true,true),/ohne Dateiexport/);
  assert.doesNotMatch(attachmentNextStep(finding,false,true),/abschließen/);
  for(const reason of ["processing_active","owner_unresolved","retry_pending","file_effect_exists"])
    assert.doesNotMatch(correctionBlockHint(reason,true,"resume"),/Zuordnung freigeben/);
  assert.match(correctionBlockHint("mail_completion_pending",true,"resume"),/bisherigen Abschluss fortsetzen/);
});
test("manual duplicate intent remains bound to one original request",async()=>{
  const values=new Map(),storage={getItem:k=>values.get(k)??null,setItem:(k,v)=>values.set(k,v),removeItem:k=>values.delete(k)};
  const intent={kind:"approve",messageId:"a".repeat(64),targetId:"b".repeat(64),payload:{request_id:"duplicate-one",expected_revision:0,finding_revision:0,finding_key:"c".repeat(64),source_sha256:"d".repeat(64),decision:"duplicate"}};
  queuePending(storage,"actor",intent);
  assert.deepEqual(readPending(storage,"actor",intent.messageId),intent);
  const key=createHash("sha256").update(JSON.stringify([intent.targetId,intent.payload.request_id])).digest("hex");
  assert.equal(await receiptMatches(intent,{correction_key:key,attachment_key:intent.targetId,decision:"duplicate"}),true);
  assert.equal(await receiptMatches(intent,{correction_key:key,attachment_key:intent.targetId,decision:"ignored"}),false);
});

test("one dialog hint respects loaded context, pending intent, archive and role for display and copy",()=>{
  const finding={status:"unknown",reason:"ambiguous_pdf"},open={canCorrect:true,archived:false,pending:false,loaded:true};
  assert.match(dialogActionHint(finding,true,open),/Zuordnung freigeben/);
  for(const change of [{loaded:false},{pending:true},{archived:true},{canCorrect:false}])
    assert.match(dialogActionHint(finding,true,{...open,...change}),/gesperrt/);
  assert.match(dialogActionHint(finding,false,open),/Leserechte/);
});
