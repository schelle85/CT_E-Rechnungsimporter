// Synthetic browser fixture for the actual components; never a production entry point.
import { useState } from "react";
import { createRoot } from "react-dom/client";
import { MantineProvider, Button } from "@mantine/core";
import "@mantine/core/styles.css";
import "../src/styles.css";
import { ProductInfo } from "../src/ProductInfo";
import { CopyHint } from "../src/CopyHint";
import ProcessDialog from "../src/ProcessDialog";
import type { ProcessDetail } from "../src/processTypes";
const aid="a".repeat(64), mid="b".repeat(64);
const finding={status:"recognized",category:"E-Rechnung",format:"ZUGFeRD/Factur-X",reason:"hybrid_invoice_structure",method:"structure",rule_version:"synthetic",warnings:["hybrid_xrechnung_metadata_version"]};
const detail={id:mid,received_at:"2026-12-01T10:00:00Z",state:"done",revision:0,completed_revision:0,archived:false,error_code:null,attachment_count:1,mail_action_confirmed:true,can_retry:false,retry_requests:[],finding_history:[],attachments:[{id:aid,message_id:mid,name:"synthetic-hybrid.pdf",status:"processed",recognition_status:"recognized",category:"E-Rechnung",current_finding:finding,original_finding:finding,can_read_original:true,can_correct:false,approval:null,sha256:"c".repeat(64),byte_size:120,storage_state:"stored",storage_target:"E-Rechnung/synthetic.pdf",storage_receipt:null,error_code:null,signature_exception:false,finding_revision:0,finding_key:"d".repeat(64)}]} as unknown as ProcessDetail;
function Fixture(){const[open,setOpen]=useState(false);return <MantineProvider><ProductInfo/><CopyHint text="Bitte die Betreuung informieren. Prüfgrund: synthetic_code"/><Button onClick={()=>setOpen(true)}>Synthetische PDF öffnen</Button><ProcessDialog detail={open?detail:null} initialAttachment={aid} settings={{version:1,preview_enabled:true,retry_enabled:true,can_edit:false}} canEdit={false} identity="synthetic-reader" csrfToken="synthetic" onClose={()=>setOpen(false)} onChanged={async()=>{}}/></MantineProvider>}
createRoot(document.getElementById('root')!).render(<Fixture/>);
