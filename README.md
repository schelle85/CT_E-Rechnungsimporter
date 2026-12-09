# CT E-Rechnungsimporter

![E-Favicon](frontend/public/favicon.svg)

Projekt für den automatischen Import von Rechnungsanhängen aus einem
Microsoft-365-Postfach über Microsoft Graph. Ziel ist die kategorisierte
SMB-Ablage von E-Rechnungen, Rechnungs-PDFs, Zahlungsavisen und Mahnungen mit einem
internen Webportal für Protokolle, Fehler und Dubletten.

## Releasevorbereitung

Der Bediennachtrag vom 09.12.2026 umfasst begrenzte SMB-Startwiederholungen,
PDF-Anzeige in einem neuen Tab mit weniger wiederholten Graph-Metadatenabrufen,
Hilfe und Produktinfo, kopierbare Betreuungshinweise und die überarbeitete
Zuordnung unbekannter Anhänge einschließlich manueller Dubletten.
Die bestehenden strengen Erkennungsregeln bleiben unverändert. Eine allgemeine
Erkennungsverbesserung oder ein SMB-Lesepfad für die Vorschau gehört nicht dazu.

Die Codeprüfung bezieht sich auf Anwendungscode `19b207d`; `7853de4` korrigiert
anschließend ausschließlich eine MariaDB-Testfixture. Der dokumentierte neue
Funktionsstand benötigt Schema009. Laufende Version, Integrationstests,
Bereitstellung und Kundenabnahme werden getrennt bestätigt; das Portal zeigt
unter **Hilfe & Produktinfo** den tatsächlichen Laufzeitpin.
Ein endgültiger Tag oder GitHub-Release ist noch nicht veröffentlicht.

[Handbuch](docs/HANDBUCH-ZUM-PRODUKT.md) und
[Technikunterlage](docs/TECHNISCHE-DOKUMENTATION.md) beschreiben den Bediennachtrag.
Der [Releaseentwurf](docs/RELEASE-VORBEREITUNG.md) führt die verbleibenden Schritte.
Der ältere [Verbesserungsnachtrag zur Kundenbesprechung](docs/NACHTRAG-VERBESSERUNGEN.md)
mit [PDF](docs/handbuecher/Nachtrag-Verbesserungen.pdf) ist ein datierter
Besprechungsentwurf; er erteilt keine pauschale Freigabe für alle Vorschläge.

## Projektstatus

**Bereitgestellt am 27. November 2026:** Auch Fehler-,
Ausfall-, Wiederherstellungs-, Zertifikats- und Testmails verwenden den vorhandenen
HTML-Rahmen der Tages-/Wochenberichte. Ursachen und technische Codes bleiben
sichtbar. Die Testmailvorschau zeigt HTML isoliert und ältere Textmails weiterhin
als Text. Versandregeln und Einstellungen bleiben erhalten.

Bei eindeutig gebundener eingebetteter XRechnung können eng geprüfte Abweichungen
des PDF-Datenstroms und der Hybridmetadaten als Warnung je Anhang sichtbar bleiben.
Die E-Rechnung wird dabei als unverändertes Original-PDF abgelegt. Harte Lese-,
XML-, Kontext- und Sicherheitsfehler bleiben gesperrt. Dies ist Formaterkennung,
keine vollständige Konformitätsprüfung. Die Grenze von zehn OCR-Seiten bleibt erhalten.

**Aktueller Betriebsstand vom 27. November 2026:** Anwendung aus
3aab05cc38c6b90b63d5b6faa162e11e91a11fb7 mit Schema008 bereitgestellt.
Datenbank und Einstellungen sind erhalten, acht Timer sowie Graph-Zugriff für
API, Verarbeitung und Benachrichtigungen sind bestätigt. Alle sieben automatischen
Mailarten verwenden jetzt das gemeinsame HTML-Layout; die sichere Testmailvorschau
unterstützt HTML sowie ältere Textpayloads. Die frühere Outlook-Sichtprüfung der
Tagesberichte bleibt ein datierter Nachweis; die neuen Vorlagen sind gezielt geprüft.
Die bereits enthaltene RC03-Statuskorrektur erklärt gemeinsam fällige
Inbox-/Korrekturaufgaben ohne erfundenen eigenen Erfolgsbeleg. Wochenbericht,
fachlicher Kennzahlenabgleich und Kundenabnahme bleiben offen.
Der folgende AP-Überblick dokumentiert historische
Abschlussstände und ersetzt diese aktuelle Laufzeitbindung nicht.

**Stand: 18. November 2026. AP01 ist durch den Kunden vollständig abgenommen.
AP02a–c ist im vereinbarten Grundlagenumfang technisch abgeschlossen und
bereitgestellt. AP04 ist technisch im isolierten Grundlagenumfang abgeschlossen.
AP05 ist im definierten manuellen Umfang technisch abgeschlossen und bereitgestellt:
Sechs Inboxziele und begrenzter manueller Leerlauf sind belegt.
AP06 mit echten Journalansichten, Korrekturen, technischen Wiederholungen und
PDF-Vorschau ist technisch abgeschlossen. AP07 ist geprüft und bereitgestellt:
Schema 007 sowie API und Web aus derselben festen Quelle sind getrennt bestätigt,
bestehende Instanz, LDAP-Konfiguration und Datenbankdienst erhalten.
AP08 ist im vereinbarten Umfang technisch abgeschlossen und aus
`413095f823702d39b02bc8b3c989b526fdf808d0` bereitgestellt.
Startdienst und fünf Timer sind seit 16.11.2026, 19:44:23 Europe/Berlin aktiv.
Geplante Inbox-/Korrekturläufe mit 0 Quanten sowie je ein Tages-/Wochenbericht
mit Graphannahme 202 sind bestätigt. Kontrollierter Reboot und erster geplanter
TLS-Stundenlauf um 20:00 sind belegt. Der danach um 20:15:08 separat gesetzte
Statusphasenversatz auf Sekunde 20 ist in drei aufeinanderfolgenden automatischen
Zyklen um 20:16:21, 20:17:21 und 20:18:21 mit Status active bestätigt.
Dies ist der historische AP08-Abschluss. Zum Stand vom 18.11. war AP12 aus
`d9f32a5a9c9fb642f59a13ed2550f74532fc3ebe` mit Schema008 bereitgestellt. Der echte
Wechsel auf ein neues Graph-Zertifikat ist unabhängig nativ bestätigt; die Rotationtimer
sind aktiv. Der kontrollierte AP12-Boot und die qualifiziert abgegrenzten
Wiederaufnahmezustände sind inzwischen bestätigt; siehe AP12-Übergabe.**

Der am 18.11.2026 bestätigte reguläre Eingangsstichtag ist **Montag,
23.11.2026, 00:00 Uhr Europe/Berlin (22.11.2026, 23:00 UTC)**. Der lokale
Kandidat enthielt die neue inklusive Grenze für die direkte Inbox. Seit der
Bereitstellung am 24.11. gilt dieser Stichtag im regulären Betrieb.

| Paket | Stand |
| --- | --- |
| AP00 – technische Grundlage | Abgeschlossen: SSH/SMB, Zertifikate und begrenzter Graph-Zugriff einschließlich Testversand geprüft. |
| AP01 – Design und Grundbetrieb | Docker-/MariaDB-/HTTPS-Grundbetrieb und Oberfläche unabhängig geprüft und bereitgestellt. HTTP leitet auf HTTPS um. |
| AP01 – AD und Administration | Echte LDAPS-Anmeldung, Gruppenrechte, sichere Sitzungen, versionierte Einstellungen und Änderungsprotokoll implementiert. Vollzugriffstest durch den Betreiber bestätigt. |
| AP01 – Kundenabnahme | Gesamtabnahme nach Kundentermin durch den Betreiber bestätigt. Bestehende AD-Anmeldung bleibt; SSO wurde verworfen. |
| AP02 – Graph und Postfacheingang | Abgeschlossen: echte Zertifikatsanmeldung und gefilterter Leerabruf bestätigt; fünf Inbox-Zielordner samt Wiederverwendung live geprüft. Paging, Anhangabruf und getrennte persistente Aktionen isoliert geprüft; additives Schema003 bereitgestellt. |
| AP03 – Anhänge erkennen | Revision4: Quellprüfung bestanden, separates Runtimeimage gebaut und isolierter Dateinachtest abgeschlossen. Unbekannt sowie Mahnung/Zahlungserinnerung ergänzt. Fachliche Restfälle und Gesamtabnahme bleiben offen. |
| AP04 – SMB-Ablage und Dubletten | Grundlagen technisch abgeschlossen: Quellreview, 115 native Backendtests einschließlich aller 28 AP04-Tests sowie fünf synthetische Fälle auf echtem CIFS bestanden. In AP05 in den gemeinsamen manuellen Pfad integriert. Siehe [AP04-Vertrag](docs/AP04-ABLAGE.md). |
| AP05 – gemeinsamer Verarbeitungspfad | Im definierten manuellen Umfang technisch abgeschlossen. 155 native Backendtests einschließlich 40 AP05-Gruppen, gezielte Ausgabegrenz-/Timeoutprüfung und echter synthetischer CIFS-Handoff bestanden. Schema 005 und sechstes Inboxziel Mahnung bereitgestellt; Scan/manueller Tick bestätigen 0 passende Mails/0 Quanten. Zum AP05-Abschluss blieben API/GUI unverändert. Keine Timer oder produktive Dateipublikation. Siehe [AP05-Vertrag](docs/AP05-PROCESSING.md) und [Runtime](docs/AP05-RUNTIME.md). |
| AP06 – Webprotokoll, Korrektur und PDF-Vorschau | Technisch abgeschlossen und bereitgestellt: echte Journalansichten, generationgebundene Freigabe/Retry, Einstellungen, Archiv und großer PDFdialog. Native006-/Sicherheits-/Konkurrenzprüfungen sowie fünf isolierte Browsergruppen mit sichtbarer Original-PDF bestanden. Kundenmigration auf006, Dienstpins, HTTPS und leeres echtes Journal getrennt zurückgelesen. Siehe [AP06](docs/AP06-WEB.md). |
| AP07 – Berichte und Benachrichtigungen | Technisch abgeschlossen und bereitgestellt aus `5ecfd59270b63947d3f92af98a1b9f8e5a267aeb`, Schema 007. A/B vollständig geprüft, C-Quellenreview, 21 C-Fälle auf MariaDB und acht isolierte HTTPS-Browsergruppen bestanden. Administration→Berichte, Benachrichtigungseinstellungen, feste Vorschau/Testaktion, Verlauf und Zertifikats-/Loginhinweise geliefert. Echte Graph-Zertifikatsanmeldung und genau eine feste Testmail mit HTTP 202/Reservierung 1/getrenntem Statusabgleich bestätigt; Empfang im eigenen Abnahmepostfach nachgewiesen. Zum AP07-Abschluss blieb die Automatik inaktiv. Siehe [AP07](docs/AP07-NOTIFICATIONS.md) und [Betreiberweg](docs/AP07-OPERATOR.md). |
| AP12 – Graph-Zertifikatsrotation und Adminreiter | d9 bereitgestellt, Schema008. Echte neue Übernahme mit drei Verbrauchern und Abschlussproof unabhängig nativ bestätigt; SQL overlap und aktive Rotationtimer. Der erste Versuch kehrte kontrolliert zum Originalzertifikat zurück, seine Ursache bleibt offen. Genau ein AP12-Boot mit erhaltenem Kundenbetrieb bestätigt; qualifizierte Wiederaufnahmegrenzen siehe Übergabe. Die Altmaterialbereinigung wurde am 24.11. in RC01 bestätigt. Siehe [AP12](docs/AP12-GRAPH-ZERTIFIKATSROTATION.md) und [Lieferstand](docs/AP12-UEBERGABE.md). |
| AP08 – Betriebsübergang | Im vereinbarten Umfang technisch abgeschlossen. C-Quelle `413095f823702d39b02bc8b3c989b526fdf808d0` bereitgestellt; Instanz, Schema 007, Konfiguration und DBzustand erhalten. Reale HTTPSübernahme mit folgendem No-op, Notificationvorlauf ohne neue Testmail, aktive Zeitpläne und normale Leerlaufläufe bestätigt. Tages-/Wochenbericht je einmal mit HTTP 202 angenommen. Kontrollierter Wiederanlauf, geplanter TLS-Stundenlauf um 20:00 und drei automatische Statuszyklen nach dem separaten Sekunde-20-Versatz bestanden. Siehe [AP08](docs/AP08-BETRIEB.md). |
| AP09 – Dokumentation | Technische Markdown-/PDF-Unterlage, KI-Wiedereinstieg und unabhängige Abschlussprüfung bestanden. Das ebenfalls abschließend geprüfte AP11-Handbuch ist in AP09a übernommen. Vertrauliches Betriebsblatt separat; siehe [Dokumentübergabe](docs/AP09-UEBERGABE.md). Keine neue Betriebs- oder Gesamtabnahme. |
| AP11 – Nutzerhandbuch | Vollständige [Nutzer-/Administrationsanleitung](docs/HANDBUCH-ZUM-PRODUKT.md) und [PDF](docs/handbuecher/Handbuch-zum-Produkt.pdf): 24 Kapitel, zwölf synthetische Bildschirmbilder, 26 Seiten. Genau eine unabhängige Abschlussprüfung am festen Stand `b565465` mit PASS ohne notwendige Korrekturbefunde. Kundenrückmeldung zum Handbuch bleibt offen. |
| AP10 – Wöchentliche Wartung | Aus `10cea808` installiert, nativ und unabhängig geprüft; Bereitstellung PASS. Sonntagstimer seit 18.11.2026, 11:24:12 Europe/Berlin enabled/active/waiting; erster Termin 22.11.2026 um 03:00 Berlin. Alter Upgrade-Timer disabled/inactive. Lesende Nachkontrolle Sonntag 03:30 Berlin übernommen und aktiv. Erster echter Sonntags-/Bedarfsbootlauf offen. [Wartung](docs/AP10-WARTUNG.md), [Nachtrag](docs/WARTUNGSNACHTRAG.md), [PDF](docs/handbuecher/Wartungsnachtrag.pdf). |
| AP07-Nachtrag – Berichtsmails | Seit 18.11.2026 freigegeben. HTML-Layout im Portalstil für Tages-/Wochenberichte seit 24.11. bereitgestellt. Die Abnahme der ersten regulär neu erzeugten Berichte in Outlook bleibt offen. [Umfang](docs/ARBEITSPLAN.md#nachtrag-zu-ap07-nach-ap12). |

Der begrenzte Titelvariantennachtrag wurde unabhängig geprüft und aus `e49ccdb`
als separates Runtimeimage gebaut. Die zusätzlichen Pre-Notifikations- und datierten
Mahnungsüberschriften wurden im isolierten Dateinachtest bestätigt. Verbleibende
fachliche Restfälle sind davon getrennt; eine Gesamtfreigabe folgt daraus nicht.

Die Mailzielpriorität für gemischte Anhänge ist seit 13.11.2026 fachlich bestätigt;
siehe [Anforderungen](docs/ANFORDERUNGEN.md#mailabschluss-und-fahne). Ihre Umsetzung
ist im gemeinsamen AP05-Verarbeitungspfad implementiert und geprüft.

AP04 liefert die geprüfte Ablagebibliothek und ein additives Ablageregister.
Die anschließende AP05-Integration ist isoliert sowie mit synthetischen Quellen
auf echtem CIFS geprüft. Historische Entnahmeproben prüfen die Wiederaufnahme
anhand bestehender Ablagebelege. DMS-Anbindung, -Konfiguration und -Prüfung liegen
vollständig außerhalb des Auftrags und sind keine AP06-Abnahmebedingung.

AP06 zeigt ausschließlich tatsächlich gespeicherte Journalvorgänge; eine leere
Datenbank ergibt eine leere Ansicht. Die frühere Demo-API ist entfernt.
Die Kundenoberfläche läuft seit 24.11. auf dem oben genannten RC03-Stand. Anmeldung und
Administration verwenden die bestehende AD-Anbindung; die echte AD-Abnahme aus
AP01 bleibt der historische Nachweis. Eine neue tatsächliche Kundenanmeldung
nach AP07 ist nicht nachgewiesen. Ein Empfangsnachweis der Testmail liegt ausschließlich
für das eigene Abnahmepostfach vor. Drei Empfänger sind privat konfiguriert.

## RC03-Nachtrag vom 24. November 2026

- Die XRechnung-3.0-Extension wird für UBL-Invoice mit exakt dieser Profilkennung
  erkannt: `urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0#conformant#urn:xeinkauf.de:kosit:extension:xrechnung_3.0`.
- Bestellreferenzfelder in Rechnungs-PDFs werden nur bei belegtem Rechnungs- und
  Referenzkontext berücksichtigt. Eigenständige Bestellungen und widersprüchliche
  Dokumentarten bleiben von dieser Ausnahme getrennt.
- Die Oberfläche trennt den gespeicherten Anhangsbefund vom Mailabschluss und
  nennt den passenden nächsten Schritt. Eine bei der letzten Prüfung nicht
  unterstützte Profilkennung belegt keinen Lieferantenfehler. Eine bereits
  erledigte Outlook-Fahne erfordert eine ausdrückliche Entscheidung und wird
  nicht automatisch zurückgesetzt.

Dies ist Formaterkennung, keine vollständige Norm- oder Geschäftsregelvalidierung.
Originaldateien bleiben unverändert. Erstbefunde und nachfolgende Entscheidungen
bleiben im Journal nachvollziehbar. Originalanzeige, Zuordnung und technische
Wiederholung verwenden weiterhin die bestehenden Rollen und Freigaben.

## Technische Unterlagen

Die [technische Dokumentation](docs/TECHNISCHE-DOKUMENTATION.md) und ihre
[PDF-Ausgabe](docs/handbuecher/Technische-Dokumentation.pdf) beschreiben den
festen Produktstand d9/008. Der Dokumentstand AP09 ist davon getrennt.
[KI-Wiedereinstieg](docs/KI-DOKUMENTATION.md), [Dokumentationsplan](docs/DOKUMENTATIONSPLAN.md)
und [Übergabestatus](docs/AP09-UEBERGABE.md) nennen Prüfgrenzen und offene Lieferteile.
Die führende [Nutzeranleitung](docs/HANDBUCH-ZUM-PRODUKT.md) mit [PDF](docs/handbuecher/Handbuch-zum-Produkt.pdf)
erklärt alle gelieferten Bedienbereiche. Ein vertrauliches Betriebsblatt wird separat
übergeben. Die Technikunterlage vom 17.11.2026 bleibt als geprüfte Ausgabe unverändert;
ihre damalige Handbuchlücke wird durch die aktuelle AP11-Lieferung ergänzt.

## Aufbau und verfügbare Funktionen

- Linux und Docker Compose mit getrennten API-, Web- und Datenbankcontainern.
- Python/FastAPI mit SQLAlchemy, PyMySQL und Alembic; React/TypeScript mit
  Vite und Mantine; persistente MariaDB; Nginx als HTTPS-Reverse-Proxy.
- Bestehende Windows-AD-Konten über LDAPS mit CA- und Hostnamenprüfung,
  konfigurierbaren Servern und direkten Gruppenmitgliedschaften.
- Vollzugriff für die Verwaltungsgruppe; Einstellungen und Änderungsprotokoll
  für die Lesergruppe schreibgeschützt. Schreibrechte werden im Backend geprüft.
- Serverseitige Sitzungen, sichere Cookies, CSRF-Schutz, Anmeldebegrenzung,
  Abmeldung und erneute Prüfung von Kontostatus und Gruppenrechten.
- Geschützte LDAP-Konfiguration mit Kandidatenprüfung, Versionshistorie und
  Betreiber-Rückweg. Geheimniswerte werden nicht zurückangezeigt.
- Geprüfte Host-SMB-Mounts für Dokumentablage und vorhandene TLS-Zertifikate;
  Quellcode und Datenbank liegen auf lokalem VM-Speicher.
- Manuelle Graph-Betreiberprofile: Lesen ohne Datenbankzugriff, Aktionen mit
  persistentem Journal und Migration ausschließlich im internen Datenbanknetz.
  Für den geschützten Originalabruf erhält der API-Service zusätzlich genau zwei
  nur lesbare Einzeldateien für Graph-Konfiguration und Zertifikatsanmeldung.
  Für Benachrichtigungen kommt ein eigener, vom LDAP-Konfigurationsschlüssel
  unabhängiger Schlüssel hinzu.
  Der Vorschauprozess erlaubt ausschließlich GET. Der Migrationsdienst erhält
  diese Bindungen nicht; API und Migration erhalten weder CIFS noch Docker-Socket.
- Echte Journalübersicht mit Suche, Filtern und Seitenwahl; Details zeigen Erstbefund,
  aktuellen Befund, Freigaben, Wiederholungen, Ablagebelege und verständliche Fehler.
- Unbekannte Anhänge einzeln ausdrücklich zuordnen; technische Wiederholungen
  getrennt freigeben. Schreibaktionen benötigen Verwaltungsrechte und CSRF-Nachweis.
- PDF-Originale im großen Dialog lesen, im neuen Tab öffnen oder unverändert
  herunterladen. Andere Formate werden als Download angeboten. Zwei gleichzeitige
  Originalantworten bis je 25 MiB, privater Vorschauspeicher mit 128 MiB und feste Fristen.
- Reines Webarchiv nach zwei Kalenderjahren; keine Datenlöschung oder Mailbewegung.
- Administration mit getrennten Berichten, Benachrichtigungen
  und Verbindungseinstellungen. Tages-/Wochen-/freie Berichtszeiträume verwenden
  echte Journalwerte; Lesen erzeugt keinen Versandauftrag. Benachrichtigungen haben
  versionierte Einstellungen, feste Testvorschau und gespeicherten Versandverlauf.
  Zertifikatswarnungen erscheinen im Portal und zusätzlich nach Login für beide Rollen.
  Gespeicherte Zeiten aktivieren keine Jobs; die dauerhafte Aktivierung gehört zu AP08.

### Bereitgestellter AP12-Stand

Stand: 17. November 2026. AP12 ist aus `d9f32a5a9c9fb642f59a13ed2550f74532fc3ebe`
bereitgestellt, Schema008. Der echte Zertifikatswechsel ist unabhängig nativ bestätigt:
`committed/new`, SQL-Zustand `overlap`, alle drei Verbraucher und eigener
Abschlussproof. Genau ein kontrollierter AP12-Kundenboot ist erfolgt. Danach sind
Kunden-API, Datenbank und Nginx unverändert erhalten; neues Graph-Zertifikat,
sieben Timer, CIFS und HTTPS sind bestätigt. Die qualifizierten
Wiederaufnahmebelege und ihre Grenzen stehen in der [Übergabe](docs/AP12-UEBERGABE.md).
Produktive Altkeybereinigung nach Ablauf der Überlappung bleibt gesondert offen.

- Administration → Graph-Zertifikat mit aktuellem Fingerprint/Ablauf, getrennten
  Prüf-/Versuchs-/Erneuerungszeiten, Überlappung, Bereinigung und Auftragsverlauf.
- GR_CEO liest; GR_Rechnung kann die automatische Erneuerung erlauben und
  „Jetzt erneuern“ auslösen. Der Klick speichert einen gebundenen Auftrag.
  Antwortverlust, Neuanmeldung und mehrere Fenster behalten dessen ursprüngliche UUID.
- Gemeinsamer Rootablauf für manuelle und automatische Anforderungen: lokaler
  Nachfolger, einmalige Registrierung, frische Anmeldung, drei tatsächliche
  Verbraucher und gesonderter Abschlussproof vor dauerhafter Freigabe.
- Feste Tagesprüfung um03:35 Europe/Berlin, Erneuerungsbeginn ab30 Tagen Restzeit
  und minütliche Auftragsbearbeitung. Gespeicherte Einstellung und nachgewiesene
  Hosttimer bleiben getrennte Angaben; veralteter Status ist unbestätigt.
- Überlappung höchstens sieben Tage innerhalb der Altgültigkeit, gezielte
  Bereinigung ausschließlich eigener Altkeys/-dateien und gebundener Rückweg.
  Vorhandenes Altmaterial bleibt bis zur ausdrücklichen Rootzuordnung unverwaltet.

Die isolierte [Browserabnahme](docs/AP12-BROWSERPRUEFUNG.md) verwendet das gebaute
Frontend und private APIfixtures; sie behauptet keine neue echte ADanmeldung.
Der erste echte Wechselversuch endete kontrolliert auf dem alten Zertifikat; seine
ursprüngliche Fehlerursache bleibt unbelegt. Ein ausdrücklich getrennter zweiter Auftrag
wurde nach lesendem Abgleich seiner unklaren Registrierung unter derselben
ursprünglichen Auftragsidentität erfolgreich fortgesetzt. Der erste Fehlversuch und sein
registrierter Kandidat bleiben getrennt erhalten; der Erfolg des zweiten belegt keine
nachträgliche Erklärung oder Behebung der ersten Ursache.
Führender [Lieferstand und Betriebsübergabe](docs/AP12-UEBERGABE.md).

Der Zugang erfolgt ausschließlich im Kundennetz beziehungsweise über die
vorgesehene VPN und die konfigurierte HTTPS-Adresse. Tatsächliche Hostnamen,
Konten und Zugangsdaten werden separat verwaltet.

Der gemeinsame manuelle Backendpfad verbindet Graph, Erkennung, SMB-Ablage,
Dubletten und Mailabschluss. Webprotokoll, Korrekturoberfläche und Archiv sind in
AP06 implementiert und isoliert geprüft. Benachrichtigungen sind mit AP07
bereitgestellt. AP08 ist im vereinbarten Umfang technisch abgeschlossen und die
Zeitplanung seit 16.11.2026 aktiviert. Normale Leerlaufläufe, zwei automatische
Berichtsannahmen, Wiederanlauf nach kontrolliertem Reboot und TLS-Stundenlauf um
20:00 sind belegt. Drei automatische Kontrollzyklen bestätigen den anschließend
separat gesetzten Statusversatz auf Sekunde 20.
Bestehende frei lizenzierte Bibliotheken werden vor Eigenentwicklung geprüft.

Der vereinbarte [GUI-/Erkennungsnachtrag](docs/ANFORDERUNGEN.md#webkorrektur-und-erkennungsverbesserung)
gehört zu AP05/AP06: unbekannte Anhänge gezielt zuordnen, freigeben und verarbeiten;
bestätigte Korrekturen für spätere geprüfte Erkennungsregeln nutzen. Oberfläche und
Freigabeschreibwege sind implementiert. Eine Freigabe erzeugt zunächst einen
dauerhaften Auftrag; der vorhandene manuelle Korrekturmodus übernimmt ihn.
Die 5-/15-Minuten-Zeitplanung ist seit 16.11.2026 aktiviert. Einzelne Zuordnungen ändern keine
globalen Erkennungsregeln; AP03 bleibt eingefroren.

## Prüfstand

- AP06: additive Migration 005→006 mit erhaltenen Altzeilen und Instanzkennung,
  aktuelle Sperr-/Retry-/Freigabeprüfungen und geschützte Originalantworten nativ
  geprüft. Fünf vollständige Browsergruppen bestanden: Rollen/PDF/Download/Mobil,
  Freigabe und Retry trotz Antwortverlust/Neuanmeldung, Teilvorgänge/Archiv/Quellfehler
  sowie zwei langsame 25-MiB-Streams über Nginx. Rund 100 MiB Spitze im 128-MiB-Speicher;
  dritter Abruf mit HTTP 503, nach Frist beide Plätze frei und temporäre Dateien entfernt.
  Die echte PDF-Seite wurde im Dialog und neuen Tab visuell geprüft. Isolierte
  Testjournale sind kein Import alter Kundenmails. Die Kundenbereitstellung ist
  getrennt belegt: Schema 006, erhaltene Instanz/Konfiguration und Datenbank,
  neue API/Web, HTTPS im Journalmodus, HTTP-Weiterleitung und Zugriffsschutz.
  Vollständiger Graph-GET-Scan findet weiterhin 0 passende Mails/Anhänge ab dem
  unveränderten Stichtag. Eine erneute tatsächliche Kundenanmeldung für AP06
  wurde nicht durchgeführt; Rollen und Bedienabläufe sind isoliert geprüft.
- AP04: Quellreview bestanden; 115 native Backendtests ohne Fehler oder Skips,
  einschließlich aller 28 AP04-Tests, isolierter MariaDB-Migration/Persistenz und
  API-Kompatibilität. Davon getrennt fünf echte CIFS-Fälle mit synthetischen Dateien
  bestanden: unveränderte Ablage, Dublette, Größenkollision ohne Überschreiben,
  No-replace sowie Wiederaufnahme nach simulierter DMS-Entfernung. Unabhängiger
  Readback und Cleanup bestätigt; Kundencontainer unverändert gesund.
- AP03: Erkennungs-, OCR- und Lesegrenzen synthetisch geprüft. Revision4 einschließlich
  der Abschnittsgrenzen unabhängig im Quellreview bestätigt; separates Runtimeimage
  aus diesem Stand gebaut und im isolierten Dateinachtest verwendet. Originale und
  historische Ergebnisse erhalten. Die verbleibenden fachlichen Zuordnungen brauchen
  weitere Abstimmung; keine allgemeine Erkennungsqualität oder Gesamtfreigabe ableiten.
- AP02: 66 Backendtests auf isolierter MariaDB 12.3 bestanden, einschließlich
  Paging-/Deadline-/Downloadfehlern, Aktionswiederaufnahme und Konkurrenz.
  Additive003-Migration erhält die Instanzkennung; bisherige API bleibt kompatibel.
- Echte Graph-Leseprobe vollständig mit null Nachrichten vor dem festgelegten
  Stichtag. Fünf direkte sichtbare Inbox-Ziele unabhängig geprüft; ein zweiter
  Ordnerlauf verwendet dieselben IDs und abgeschlossenen Journalzustände wieder.
  Live wurden keine Nachrichten verschoben oder gekennzeichnet. Der leere
  Abruf ersetzt keine Paging-/Move-/Flag-Prüfung; diese erfolgte isoliert.
- 20 Backendtests einschließlich Rollen, Sitzungen, CSRF, Kontosperre,
  Rechteentzug, Konfigurationswechsel und TLS-Fehlerpfaden bestanden.
- Vier Node-Tests für den Loginablauf und drei Browserproben für erneuerte
  Voranmeldung sowie die Leseransicht bestanden.
- Echte MariaDB-/CLI-Migrationen, API-Start und Persistenz isoliert geprüft.
- Kundenbereitstellung mit unveränderter Instanzkennung und erhaltenem
  Datenbankcontainer; HTTPS, Weiterleitung, Zugriffsschutz und Cookieflags geprüft.
- SVG-Auslieferung, MIME-Typ, Sicherheitsheader und Favicon-Darstellung bei
  16 und 32 Pixeln geprüft.

Quellstände und technische Bereitstellungsbelege wurden unabhängig unter Astra
geprüft. Isolierte LDAP-/Browsertests ersetzen keine tatsächliche Benutzerabnahme;
der Betreiber hat am12.11.2026 die vollständige Kundenabnahme gemeldet.
Diese Kundenabnahme betrifft AP01. AP03-Quellprüfung, separater Runtime-Nachtest und
fachliche Gesamtabnahme sind getrennte Schritte. Der Classifier-Nachtest hat keine
laufende API-/Web-/Datenbankinstanz ersetzt und keinen Produktivworker gestartet.
Erkannte PDF-/E-Rechnungen sollen künftig automatisch weiterlaufen; nur Unbekannt
braucht Benutzerklärung. Korrekturoberfläche und Freigabeschreibwege sind in AP06
implementiert und isoliert geprüft.
Der gemeinsame manuelle Wiederaufnahmepfad ist in AP05 implementiert und geprüft.
Zum AP05-/AP06-Abschluss blieb die 5-/15-Minuten-Zeitplanung inaktiv;
die aktuelle Aktivierung gehört zum oben beschriebenen AP08-Stand.

## Unterlagen

- [Anforderungen](docs/ANFORDERUNGEN.md)
- [Arbeitspakete](docs/ARBEITSPLAN.md)
- [Dokumentationslieferungen](docs/DOKUMENTATIONSPLAN.md)
- [KI-Dokumentation und Wiedereinstieg](docs/KI-DOKUMENTATION.md)
- [Arbeitsregeln für beteiligte KI-Chats](AGENTS.md)
- [AP01: Anmeldung, Konfiguration und Betreiberabläufe](docs/AP01-SECURITY.md)
- [AP02: Graph-Vertrag und isolierte Prüfung](docs/AP02-GRAPH.md)
- [AP03: Erkennungsumfang, Isolation und Prüfungen](docs/AP03-RECOGNITION.md)
- [AP03: separate manuelle Testquelle](docs/AP03-TEST-SOURCE.md)
- [AP01: ursprünglicher Vorschauumfang](docs/AP01-PREVIEW.md)

Diese README nennt den aktuellen Gesamtstand. Frühere Prüfstandsangaben in
Paketdokumenten beschreiben die jeweiligen Zwischenstände; detaillierte interne
Abnahme- und Betriebsbelege werden separat geführt.

## Konfiguration und Kundendaten

Dieses Repository ist öffentlich. Es enthält keine echten Zugangsdaten, privaten
Schlüssel, Zertifikatspakete, Postfachinhalte oder kundenspezifischen
Verbindungsinformationen. Beispiele verwenden Platzhalter. Die tatsächliche
Konfiguration und interne Organisationsunterlagen werden separat verwaltet.

## Abschlusslieferungen

Zum Abschluss sind eine Kundenanleitung als PDF, eine technische Dokumentation
für Betreiber und Kunde sowie eine fortgeschriebene KI-Dokumentation als Markdown
vorgesehen. Diese entstehen aus dem tatsächlich implementierten und geprüften Stand.

## Ergänzungen für den nächsten bereitgestellten Stand

- Der Startweg prüft die beiden bereits konfigurierten CIFS-Ziele und versucht fehlgeschlagene Mounts begrenzt erneut. Andere Quellen oder unsichere Mountoptionen werden nicht übernommen. Ein unklarer Startausgang wird nicht blind wiederholt.
- Originale werden ausdrücklich in einem neuen Tab geöffnet. Erkannte hybride PDF-Rechnungen erhalten bei passender PDF-Signatur ebenfalls eine Inlineantwort. Der Download bleibt verfügbar. XML wird nicht als PDF ausgegeben. Vorschauabrufe bündeln wiederholte Graph-Metadaten nur innerhalb derselben Anfrage und prüfen Quelle/Manifest nach dem Download erneut.
- „Hilfe & Produktinfo“ zeigt den bestätigten laufenden Quellpin und öffnet das mitgelieferte Handbuch nach Anmeldung. Ein Dokumentationscommit ist keine Laufzeitversion. Ist noch keine Releaseversion hinterlegt, wird dies ausdrücklich angezeigt.
- Verständliche Anhangs- und Mailabschlusshinweise können kopiert werden. Erfolg und fehlende Clipboard-Berechtigung werden angezeigt. Das Kopieren versendet keine Nachricht.

Diese Quelländerungen ändern weder die strenge Formaterkennung noch die PDF-/OCR-Grenzen. Sie sind erst nach gesondert geprüftem Bereitstellungsstand beim Betreiber verfügbar.


Unbekannt-Bearbeitung: Eine bestätigte Einzelentscheidung aktualisiert die offene
Liste und ihre Zähler sofort. Weitere offene Anhänge bleiben sichtbar. Die
Bestätigung ist noch kein Beleg für den späteren Datei- oder Mailabschluss.
Ein Verwaltungskonto kann einen Anhang ausdrücklich als manuelle Dublette
abschließen. Dafür wird keine zusätzliche Datei exportiert und kein automatischer
KW-Dublettenbeleg erfunden. Die Mail folgt der bestehenden Dubletten-Zielregel
`unzugeordnet`, wobei Fehler und andere offene Anhänge ihre bisherige Priorität behalten.

Bei den gespeicherten Hybridbefunden `hybrid_profile_mismatch` und
`unsupported_hybrid_version` kann ein Verwaltungskonto ausdrücklich nur
„Ignorieren“ oder „Dublette“ wählen. Eine Exportzuordnung bleibt gesperrt.
Technisch fehlgeschlagene oder unsichere Dokumente erhalten dadurch keine Freigabe.
Originalbefund, Benutzerentscheidung und Bearbeitungsnachweis bleiben getrennt
nachvollziehbar. Laufende Verarbeitung, offene Wirkungen und alte Revisionen
werden weiterhin geschützt. Der bisherige Abschluss kann nur über den vorhandenen,
zustandsgeprüften Wiederaufnahmepfad fortgesetzt werden.

Diese Erweiterung benötigt die additive Migration `009_manual_duplicate`, die
nur die zulässigen Entscheidungswerte erweitert. Historische Zeilen werden nicht
umgeschrieben. Ein Rückweg auf ältere Software muss neue Entscheidungen erhalten
und vor Bereitstellung separat geprüft sein. Kein destruktiver Schema-Downgrade.
