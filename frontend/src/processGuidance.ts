type Finding = { status: string; reason: string; warnings?: string[] } | null;
const ambiguous = new Set(["ambiguous_pdf", "ambiguous_invoice", "ambiguous_payment_advice", "ambiguous_reminder", "ambiguous_mixed_document"]);

export function findingWarnings(value: Finding): string[] {
  const labels: Record<string, string> = {
    pdf_stream_missing_checksum: "PDF-Strukturprüfung: Ein vollständig lesbarer Datenstrom hat einen unvollständigen Prüfsummenabschluss. Die Originaldatei bleibt unverändert.",
    hybrid_xrechnung_metadata_version: "PDF-Metadaten: Die angegebene Hybridversion weicht ab. Die eingebettete XRechnung wurde anhand ihrer XML-Struktur erkannt. Das ist keine vollständige Konformitätsprüfung.",
  };
  return (value?.warnings ?? []).filter(code => Object.hasOwn(labels, code)).map(code => labels[code]);
}

export function recognitionText(value: Finding): string {
  if (!value) return "Ein aktueller Befund steht noch aus.";
  if (value.reason === "unsupported_invoice_profile") return "Bei der letzten Prüfung wurde dieses Rechnungsprofil nicht unterstützt.";
  if (value.reason === "ambiguous_mixed_document") return "Das PDF enthält Hinweise auf verschiedene Dokumentarten. Auch eine Bestellreferenz kann die Erkennung beeinflussen.";
  if (["malformed_xml", "malformed_invoice", "unsafe_xml", "unsupported_invoice_namespace"].includes(value.reason)) return "Die XML-Datei konnte nicht sicher als unterstützte Rechnung gelesen werden. Datei und Formatunterstützung müssen geprüft werden.";
  if (value.status === "failed") return "Der Abruf oder die technische Prüfung ist fehlgeschlagen.";
  if (value.status === "unknown") return ambiguous.has(value.reason)
    ? "Die Dokumentart ist nicht eindeutig. Bitte den Anhang im Original prüfen."
    : "Der Befund enthält einen Struktur- oder Formatkonflikt. Eine Zuordnung als Rechnung ist gesperrt.";
  return value.status === "recognized" ? "Die Dokumentart wurde erkannt." : "Der Anhang wurde gemäß dem protokollierten Befund ausgenommen.";
}

export function attachmentNextStep(value: Finding, canEdit: boolean, canCorrect: boolean): string {
  if (!value) return "Bitte den nächsten Verarbeitungsbefund abwarten.";
  if (value.reason === "unsupported_invoice_profile") return "Bitte die Betreuung informieren.";
  if (value.status === "unknown" && ambiguous.has(value.reason)) {
    if (!canEdit) return "Sie haben Leserechte. Bitte das Original prüfen und ein Verwaltungskonto um die Zuordnung bitten.";
    return canCorrect ? "Bitte das Original prüfen und nur bei eindeutiger Dokumentart die passende Zuordnung freigeben. Bei Zweifeln die Betreuung hinzuziehen."
      : "Die Zuordnung ist derzeit gesperrt. Bitte zuerst den Mailabschluss und die Vorgangshinweise klären lassen.";
  }
  if (value.status === "unknown" && canEdit && canCorrect) return "Sie können diesen Anhang ausdrücklich ohne Dateiexport ignorieren oder als Dublette abschließen. Für einen Import muss der Struktur- oder Formatkonflikt zuerst geklärt werden.";
  if (value.status === "failed" || value.status === "unknown") return "Bitte das Original und den Befund mit der Betreuung prüfen. Eine Lieferantenkorrektur ist erst nach bestätigtem Dateifehler sinnvoll.";
  return "Bitte den Ablagebeleg und den getrennten Mailabschluss beachten.";
}

export function mailCompletionHint(errorCode: string | null, canEdit: boolean): string | null {
  if (errorCode !== "graph_existing_completed_flag") return null;
  return "Die Mail ist in Outlook bereits erledigt. Entscheiden Sie mit der zuständigen Person, ob die Markierung beibehalten oder in Outlook reaktiviert werden soll. Der Importer setzt sie nicht automatisch zurück. "
    + (canEdit ? "Bitte vor einer Wiederholung den bisherigen Mailabschluss mit der Betreuung prüfen."
      : "Sie haben Leserechte. Bitte ein Verwaltungskonto oder die Betreuung hinzuziehen.");
}


export function correctionBlockHint(reason: string | null | undefined, canRetry: boolean, retryMode?: string | null): string {
  const hints: Record<string, string> = {
    protected_finding: "Ein Struktur- oder Formatkonflikt schützt diesen Anhang vor manueller Zuordnung. Bitte den Prüfgrund mit der Betreuung klären. Die Erkennung wird dadurch nicht geändert.",
    processing_active: "Der Vorgang wird gerade verarbeitet. Bitte den Abschluss abwarten und aktualisieren.",
    owner_unresolved: "Ein früherer Verarbeitungslauf ist noch nicht sicher abgeschlossen. Bitte die Betreuung um Abgleich bitten.",
    retry_pending: "Eine Wiederholung ist bereits freigegeben. Bitte deren Ergebnis abwarten.",
    mail_completion_pending: canRetry && retryMode === "resume"
      ? "Der bisherige Mailabschluss ist noch offen. Nach Klärung des Mailhinweises können Sie unten den bisherigen Abschluss fortsetzen. Erst danach ist eine Zuordnung möglich."
      : "Der bisherige Mailabschluss ist noch offen. Bitte den Mailhinweis beachten und die Betreuung hinzuziehen.",
    file_effect_exists: "Für diesen Anhang besteht bereits ein Dateivorgang. Bitte dessen Beleg mit der Betreuung prüfen.",
    original_unconfirmed: "Das Original ist noch nicht sicher bestätigt. Bitte den Abrufbefund mit der Betreuung prüfen.",
    decision_recorded: "Für diesen Anhang ist bereits eine Entscheidung gespeichert. Bitte deren Verarbeitungsstatus beachten.",
    archived: "Archivierte Vorgänge sind schreibgeschützt.",
  };
  return hints[reason || ""] || "Dieser Vorgangsstatus erlaubt derzeit keine Zuordnung. Bitte aktualisieren und bei fortbestehender Sperre die Betreuung informieren.";
}


export function dialogActionHint(value: Finding, canEdit: boolean, gate: {canCorrect: boolean; archived: boolean; pending: boolean; loaded: boolean}): string {
  return attachmentNextStep(value, canEdit, gate.canCorrect && !gate.archived && !gate.pending && gate.loaded);
}
