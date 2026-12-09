# Vorbereitung der ersten Produktversion

Dokumentstand: 9. Dezember 2026, RC05-Übergabeentwurf mit Bediennachtrag.
Ziel: Version 1.0.0; Abnahme und Übergabedatum werden separat bestätigt.
Dies ist der Entwurf der Übergabeunterlage, keine bereits erteilte Releasefreigabe.

## Gelieferter Umfang

- Interner HTTPS-Zugang mit AD-Anmeldung; Vollzugriff und Leserechte über Gruppen.
- Automatischer Abruf der direkten Inbox über Microsoft Graph, unabhängig vom
  Gelesenstatus; Eingang ab 23.11.2026, 00:00 Uhr Europe/Berlin.
- Erkennung von ZUGFeRD/XRechnung, Rechnungs-PDF, Zahlungsavis, Mahnung und
  Unbekannt; Originalablage nach Jahr, Monat und Kalenderwoche, Dublettenprüfung.
- Journal, Suche, Filter, Original-PDF-Vorschau, fachliche Zuordnung unbekannter
  Anhänge, kontrollierte technische Wiederholung und Webarchiv.
- Tages-/Wochenberichte im Portalstil, konfigurierbare Benachrichtigungen,
  Zertifikatswarnung und Administration der Graph-Zertifikatsrotation.
- Regelmäßiger Betrieb, TLS-Übernahme und sonntägliche Linuxwartung mit
  bedarfsabhängigem Neustart und getrennter Nachkontrolle.

## Bediennachtrag

N02, N03 Variante A, N05, N06 und N07 sind zur Umsetzung freigegeben:
begrenzte SMB-Startwiederholung, ausdrückliche PDF-Anzeige in neuem Tab mit
gebündelten Graph-Metadatenabrufen, Hilfe/Produktinfo, kopierbare Hinweise und
verbesserte Zuordnung samt manueller Dublette. Strenge Erkennung bleibt erhalten;
N01/N04 und SMB-Vorschau sind nicht Teil dieses Auftrags. Anwendungscode19b207d
ist unabhängig geprüft;7853de4 ergänzt nur eine MariaDB-Testfixture. Native Tests,
kanonische Images, Schema008→009, geprüfter Rückweg und kontrollierte
Bereitstellung werden separat belegt. Handbuch und Technik sind fortgeschrieben.

## Bisheriger belegter Lieferstand vor dem Nachtrag

Bereitgestellte Programmquelle vom 27.11.:
3aab05cc38c6b90b63d5b6faa162e11e91a11fb7, Datenbankschema 008.
Die erste reguläre Charge mit 13 abgeschlossenen Mails und 14 unverändert
abgelegten Originaldateien ist am 24.11. nachgewiesen. Der PDF/XRechnung-Mischfall
und verständliche Hinweise je Anhang wurden gezielt verbessert.
Dokumentänderungen führen zu keiner neuen Programmbereitstellung.

Die zusätzliche RC03-Statuskorrektur ist bereitgestellt und geprüft. Bei gemeinsam
fälligen Inbox-/Korrekturtriggern bleibt eine noch vorgemerkte Aufgabe als
zurückgestellt erkennbar; sie erhält keinen erfundenen eigenen Erfolgsbeleg.
Neue Tagesberichte sind empfangen und das neue Layout ist in Outlook geprüft.

Alle sieben automatischen Mailarten verwenden seit dem 27.11. denselben
HTML-Rahmen. Eng geprüfte PDF-Datenstrom- und Hybridmetadatenabweichungen
werden bei eindeutig gebundener unterstützter XRechnung als Warnung angezeigt;
die unveränderte Original-PDF wird passend abgelegt. Harte Struktur-/XML-/
Sicherheitsfehler und die Grenze von zehn OCR-bedürftigen Seiten bleiben gesperrt.

Die Nachprüfung am 05.12. bestätigt den regulären Wartungslauf vom 29.11.
einschließlich Paketabschluss, notwendigem Neustart und Wiederanlauf.
Ein DNS-bedingter Mountfehler beim zusätzlichen Start am 05.12. ist über den
vorhandenen Wiederanlauf behoben. Beide CIFS-Mounts, acht Timer, Graph-Zulassung
und frische Statusbelege am aktuellen Boot sind bestätigt. Vor der endgültigen
Freigabe ist der dann aktuelle Betrieb erneut zu bestätigen.

## Vor der endgültigen Freigabe

1. Tatsächliche Kundenabläufe mit beiden AD-Rollen sowie Berichtszahlen und den
   ersten neu erzeugten Wochenbericht in Outlook fachlich abnehmen.
2. Aktuellen Betrieb einschließlich Wartung, Sicherung und vereinbartem
   Restoreumfang anhand des vertraulichen Betreiberprotokolls bestätigen;
   zukünftige reguläre Graph-Erneuerung als Betriebsaufgabe übergeben.
3. Finalen Programm- und Dokumentstand sowie Image-Zuordnung festhalten;
   Releaseversion, Tag und Veröffentlichung erst nach Betreiberfreigabe erstellen.

## Betrieb und bekannte Grenzen

Unbekannt erfordert eine fachliche Entscheidung, ein technischer Fehler eine
gezielte Klärung. Einzelne Benutzerkorrekturen erzeugen kein automatisches Lernen.
Formaterkennung ersetzt keine vollständige fachliche Rechnungsprüfung.
Graph-Annahme einer Mail ist keine Empfangsbestätigung. Ein ausgefallener
Graph-Zugang kann nicht über denselben Zugang zuverlässig eine Warnmail senden.
Zukünftige Wartungs- und Rotationsläufe gelten erst nach tatsächlichem Ergebnis
als geprüft. Ein vorhandenes Backup ist kein bestandener Vollrestore.
Die technische DMS-Anbindung ist nicht Bestandteil des Importers.
Die PDF-Vorschau lädt weiterhin geprüft aus der Originalmail über Graph;
eine schnellere SMB-Vorschau ist ein gesonderter, noch nicht freigegebener Nachtrag.

Installation, Versionswechsel und Rückweg folgen den bestehenden
[Betriebsabläufen](AP08-BETRIEB.md) und der
[Technikdokumentation](TECHNISCHE-DOKUMENTATION.md). Ein früherer Code- oder
VM-Stand setzt externe Mail-, Datei- und Graph-Wirkungen nicht zurück.

## Übergabeunterlagen

- [Handbuch](HANDBUCH-ZUM-PRODUKT.md) und [PDF](handbuecher/Handbuch-zum-Produkt.pdf).
- [Technische Dokumentation](TECHNISCHE-DOKUMENTATION.md) und [PDF](handbuecher/Technische-Dokumentation.pdf).
- [Wartungsnachtrag](WARTUNGSNACHTRAG.md) und [PDF](handbuecher/Wartungsnachtrag.pdf).
- [KI-Wiedereinstieg](KI-DOKUMENTATION.md).

Anschlussdaten, Schlüssel, Betreiberkontakte, Prüfnachweise und das ausgefüllte
Abnahmeprotokoll werden getrennt vertraulich übergeben.
