import { Button, Text } from "@mantine/core";
import { useClipboard } from "@mantine/hooks";

export function CopyHint({ text }: { text: string }) {
  const clipboard = useClipboard({ timeout: 2500 });
  return <div><Button size="xs" variant="subtle" onClick={() => clipboard.copy(text)}>
    {clipboard.copied ? "Hinweis kopiert" : "Hinweis kopieren"}
  </Button>{clipboard.error && <Text role="alert" size="xs" c="red">Kopieren ist hier nicht erlaubt. Bitte den Hinweis markieren und manuell kopieren.</Text>}
    {clipboard.copied && <Text role="status" size="xs">Der Hinweis wurde in die Zwischenablage kopiert.</Text>}
  </div>;
}
