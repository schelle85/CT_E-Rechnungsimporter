import { createRoot } from "react-dom/client";
import { MantineProvider } from "@mantine/core";
import "@mantine/core/styles.css";
import "../src/styles.css";
import App from "../src/App";
const reader=new URLSearchParams(location.search).has("reader");
createRoot(document.getElementById("root")!).render(<MantineProvider><App user={{guid:"synthetic-user",dn:"synthetic",username:"Testkonto",role:reader?"reader":"admin"}} csrfToken="synthetic" onLogout={async()=>{}} onReauthenticate={async()=>{}}/></MantineProvider>);
