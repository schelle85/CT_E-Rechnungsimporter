import { useEffect, useState } from "react";
import { Alert, Anchor, Button, Modal, Stack, Text } from "@mantine/core";
import { api } from "./api";
type Info = { source_commit: string | null; version: string | null; handbook_available: boolean; handbook_url: string };
export function ProductInfo() {
  const [opened, setOpened] = useState(false), [info, setInfo] = useState<Info | null>(null), [error, setError] = useState("");
  useEffect(() => {
    if (!opened) return;
    const controller = new AbortController(); setInfo(null); setError("");
    api<Info>("/api/product", { signal: controller.signal }).then(setInfo).catch(e => { if (!controller.signal.aborted) setError(e instanceof Error ? e.message : "Produktinfo ist nicht verfügbar."); });
    return () => controller.abort();
  }, [opened]);
  return <><Button size="xs" variant="subtle" onClick={() => setOpened(true)}>Hilfe & Produktinfo</Button>
    <Modal opened={opened} onClose={() => setOpened(false)} title="Hilfe & Produktinfo" centered closeButtonProps={{ "aria-label": "Produktinfo schließen" }}><Stack>
      {error && <Alert color="red">{error}</Alert>}
      {info ? <><Text>Produktversion: {info.version || "Noch keine Releaseversion hinterlegt"}</Text>
        <Text size="sm">Laufender Quellstand</Text><Text size="xs" className="break-text">{info.source_commit || "In diesem Betrieb nicht bestätigt"}</Text>
        {info.handbook_available ? <Anchor href="/api/product/handbook" target="_blank" rel="noopener">Benutzerhandbuch in neuem Tab öffnen</Anchor> : <Text>Das Handbuch ist derzeit nicht verfügbar. Bitte die Betreuung informieren.</Text>}
      </> : !error && <Text role="status">Produktinfo wird geladen …</Text>}
    </Stack></Modal></>;
}
