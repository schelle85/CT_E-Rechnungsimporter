# CT E-Rechnungsimporter

![E-Favicon](frontend/public/favicon.svg)

**Version 1.0.0 · 9. Dezember 2026**

Automatischer Import von Rechnungsanhängen aus Microsoft 365 über Microsoft Graph,
kategorisierte SMB-Ablage und internes HTTPS-Webportal mit AD-Anmeldung.
`main` ist der führende Releasezweig. Weiterentwicklung und Fehler werden über
[GitHub Issues](https://github.com/schelle85/CT_E-Rechnungsimporter/issues) verfolgt.

## Funktionsumfang

- ZUGFeRD/Factur-X und XRechnung erkennen; Originale unverändert ablegen.
- Rechnungs-PDFs, Zahlungsavise und Mahnungen zuordnen; Unbekannt und technische Fehler unterscheiden.
- Ablage nach Jahr, Monat und Kalenderwoche, ohne vorhandene Dateien zu überschreiben.
- Mailordner und Kennzeichnung mehrerer relevanter Anhänge automatisch pflegen.
- Journal, Suche, Filter und ausdrückliche Zuordnung unbekannter Anhänge, einschließlich manueller Dubletten ohne erneuten Dateiexport.
- PDF im neuen Browser-Tab anzeigen; Metadatenabrufe innerhalb einer Anfrage bündeln.
- AD-Gruppenrechte für Verwaltung und Leser, Hilfe/Produktinfo, Handbuch und kopierbare Betreuungshinweise.
- Tages-/Wochenberichte und Benachrichtigungen im gemeinsamen HTML-Design.
- Graph-Zertifikatsverwaltung, HTTPS-Übernahme, begrenzte SMB-Startwiederholung und geplante Linuxwartung.

## Lieferstand und Prüfung

Die bereitgestellte Anwendung basiert auf `24393b8ea2a59a3e797f67ae11d6cc5079b122de`
mit MariaDB-Schema `009_manual_duplicate`. Der Releasecommit ergänzt die README;
er verändert den Anwendungscode dieses Laufzeitpins nicht. **Hilfe & Produktinfo**
zeigt die tatsächlich laufende Quelle.

Gezielte Code-, Browser- und native Linux-/MariaDB-Prüfungen sind abgeschlossen.
Die getrennte Betriebsnachlese bestätigt API, Datenbank, HTTPS, Graphzugriff,
beide CIFS-Mounts und acht aktive Zeitpläne. Bestehende Daten und Einstellungen
bleiben erhalten. Die Erkennungsregeln wurden beim Bediennachtrag unverändert übernommen.

Die verbleibenden Sonderfälle der Deployment-/Rückwegautomatik werden in Issues
nachgehalten. Ein Versions- oder VM-Rücksprung setzt externe Mail-/Dateiwirkungen
nicht zurück; Updates benötigen den jeweils konkret geprüften Betriebsweg.
Formaterkennung ist keine vollständige fachliche Rechnungsprüfung. Benutzerkorrekturen
führen nicht zu automatischem Lernen. OCR bleibt auf zehn OCR-bedürftige Seiten begrenzt.

## Dokumentation

- [Benutzerhandbuch](docs/HANDBUCH-ZUM-PRODUKT.md) · [PDF](docs/handbuecher/Handbuch-zum-Produkt.pdf)
- [Technische Dokumentation](docs/TECHNISCHE-DOKUMENTATION.md) · [PDF](docs/handbuecher/Technische-Dokumentation.pdf)
- [Betriebsstand](docs/BETRIEBSSTAND.md) und [Betriebsabläufe](docs/AP08-BETRIEB.md)
- [Wartungsnachtrag](docs/WARTUNGSNACHTRAG.md)
- [KI-Dokumentation](docs/KI-DOKUMENTATION.md)
- [Anforderungen](docs/ANFORDERUNGEN.md) und [Arbeitsplan](docs/ARBEITSPLAN.md)

Ältere Paketunterlagen beschreiben datierte Teilstände; aktuelle Laufzeit und
konkrete Betriebsnachweise sind davon zu unterscheiden. Private Anschlussdaten,
Schlüssel, Sicherungen und interne Abrechnungsdaten gehören nicht ins Repository.

## Technik

Linux, Docker Compose, lokale MariaDB, Python-API und React/TypeScript mit Nginx.
LDAP/AD, Microsoft Graph und SMB werden über geschützte Betreiberkonfiguration
angebunden. Konkrete Einrichtung und Rückweg stehen in der technischen Dokumentation;
Beispielkonfigurationen sind vor Verwendung an die Zielumgebung anzupassen.
