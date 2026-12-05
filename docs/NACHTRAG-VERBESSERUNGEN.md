# Nachtrag zum E-Rechnungsimporter

CT Beschläge - Verbesserungswünsche und Vorschlag zur Priorisierung.

Stand: 5. Dezember 2026. **Besprechungsentwurf, keine Umsetzungsfreigabe.**
Der Nachtrag bündelt neue und bereits früher besprochene Verbesserungen. Er dient
zur gemeinsamen Auswahl von Umfang, Reihenfolge und Termin. Die bestätigte
Produktübergabe am 08.12.2026 bleibt ein eigener Termin.

## 1. Vorgeschlagene Verbesserungen

**N01 - E-Rechnungen mit begrenzten Formatabweichungen besser erkennen.**
Für zwei konkret untersuchte Konstellationen sollen zusätzliche Warnungsregeln
geprüft werden: eine überflüssige Anhangsreferenz innerhalb einer PDF und eine
abweichend ausgeschriebene Rechnungsprofilbezeichnung. Ist die eingebettete
Rechnungs-XML eindeutig zugeordnet und unterstützt, soll die Verarbeitung mit
verständlicher Warnung möglich werden. Das Original bleibt unverändert.
Ein älterer Fall kann bereits mit dem vorhandenen Erkennungsstand erneut geprüft
werden. Ein weiterer Fall mit fehlender Zuordnungsangabe benötigt eine eigene
Entscheidung und gehört nicht automatisch zu diesen beiden Regeln.

**N02 - Nach Serverstarts zuverlässiger wieder anlaufen.**
Ist die Namensauflösung oder Dateiablage beim Start kurzzeitig noch nicht
verfügbar, soll der vorhandene Startweg dies begrenzt abwarten beziehungsweise
erneut prüfen. Ein dauerhafter Fehler muss sichtbar bleiben. Die Verarbeitung
darf erst nach bestätigter Verbindung zur richtigen Ablage weiterlaufen.

**N03 - PDF-Vorschau beschleunigen und vervollständigen.**
Vorhandene Ablagen und der Zugriff auf die Originalmail sollen gezielter genutzt
werden. Auch erkannte hybride E-Rechnungs-PDFs sollen direkt im Browser erscheinen.
Die beiden möglichen Ausbaustufen sind in Abschnitt 2 beschrieben.

**N04 - Wiederkehrende Dokumente anhand bestätigter Korrekturen besser erkennen.**
Die vorhandene Zuordnung unbekannter Anhänge liefert bestätigte Beispiele.
Wiederkehrende Lieferantenmuster können daraus in kontrolliert geprüfte Regeln
oder Vorlagen überführt werden. Geeignete vorhandene Open-Source-Bausteine sollen
weiterverwendet werden. Eine Vorlagenbibliothek wie invoice2data kommt bei
nachgewiesenem Nutzen und vertretbarem Aufwand infrage. Sie ist bisher nicht
integriert. Ein Korrekturklick verändert nicht automatisch die globale Erkennung.
Der Kunde greift weiterhin nur bei unbekannten Dokumenten ein.

**N05 - Hilfe und Produktinfo ergänzen.**
Die tatsächlich laufende Produktversion und das vorhandene Benutzerhandbuch
sollen direkt über die Oberfläche erreichbar sein.

**N06 - Verständlichen Hinweis kopieren.**
Ein angezeigter Hinweis soll gezielt kopiert werden können, um ihn an die Betreuung
oder nach bestätigtem Dateifehler an den Rechnungssteller weiterzugeben.
Das Kopieren verschickt keine Nachricht.

## 2. Auswahl für die PDF-Vorschau

**Variante A - kleineren Abrufweg verbessern:** Wiederholte Abfragen beim Lesen
aus der Originalmail zusammenführen und die tatsächliche Ladezeit vor und nach
der Änderung vergleichen. Die Prüfung von Quelle und Original bleibt erhalten.

**Variante B - zuerst die vorhandene Dateiablage verwenden:** Bereits abgelegte
Dateien am protokollierten Ablageort über das angemeldete Portal öffnen. Ist die
Datei dort nicht mehr vorhanden, eine verständliche Meldung und die Auswahl
**Aus Originalmail laden** anbieten. Der Mailabruf erfolgt erst nach dieser
Auswahl. Noch nicht abgelegte Anhänge verwenden weiterhin die Originalmail.
Eine veränderte Datei wird nicht ungeprüft als Original angezeigt.

Die korrekte Browseranzeige hybrider PDF-Rechnungen gehört in beiden Varianten
zum Vorschlag. Die Varianten sind mögliche Ausbaustufen; sie werden nicht
automatisch gemeinsam beauftragt. Ein konkreter Geschwindigkeitsgewinn wird
erst nach Messung zugesagt.

## 3. Bereits vorhandene besprochene Funktionen

| Bereich | Gelieferter Umfang |
| --- | --- |
| Dokumentarten | E-Rechnung, Rechnungs-PDF, Zahlungsavis und Mahnung/Zahlungserinnerung; Unbekannt und technische Fehler getrennt. |
| Kundenkorrektur | Zuordnung je unbekanntem Anhang; anschließende Verarbeitung im bestehenden Korrekturlauf. |
| Originale und Ablage | Geschützte Originalvorschau, unveränderte Ablage, Dublettenprüfung und getrennte Verarbeitung mehrerer Anhänge. |
| Portal | Suche, Filter, Webarchiv, Berichte in Administration und bestehende Gruppenrechte. |
| Benachrichtigungen | Einheitliches Design aller sieben Mailarten, Tages-/Wochenberichte sowie Zertifikats-, Fehler- und Ausfallhinweise. |
| Betrieb | HTTPS, Graph-Zertifikatsverwaltung, regelmäßige Linuxwartung und getrennte Nachkontrolle. |
| Bedienung und Unterlagen | Portalgestaltung mit E-Favicon, Benutzerhandbuch, technische Dokumentation und Wartungsnachtrag. |

Diese Funktionen werden nicht erneut als neue Entwicklung angesetzt. N03 und N04
erweitern vorhandene Vorschau- beziehungsweise Korrekturfunktionen. Die beschriebenen
neuen Warnungsregeln ergänzen den bereits gelieferten begrenzten Warnungsumfang.

## 4. Empfohlene Reihenfolge und Grenzen

1. N01 und N02 zuerst entscheiden: konkrete Erkennungsfälle und zuverlässiger Start.
2. Für N03 eine Ausbaustufe auswählen.
3. N04 anhand bestätigter Beispiele und wiederkehrender Muster eingrenzen.
4. N05 und N06 als Komfortergänzungen einordnen.

Für die Übergabe am 08.12. werden nur ausdrücklich ausgewählte und vollständig
geprüfte Änderungen eingeplant. Größere Erweiterungen können als Folgepaket
umgesetzt werden. Dieser Nachtrag sagt keine Umsetzung aller Punkte bis zur
Übergabe zu.

Beschädigte Dateien oder widersprüchliche Rechnungsprofile bleiben zur Klärung
sichtbar. Die Erkennung ersetzt keine vollständige fachliche Rechnungsprüfung.
Die vereinbarten Schutzgrenzen für Seiten und Texterkennung bleiben bestehen.
Eine zusätzliche Windows-SSO-Anmeldung und ein SMB-CSV-Export sind derzeit nicht
beauftragt. Die technische DMS-Anbindung bleibt gesondert organisiert.

## 5. Bestehende Übergabe- und Abnahmeaufgaben

Unabhängig von neuen Verbesserungen bleiben die fachliche Bedien- und
Berichtsabnahme, die Bestätigung des Sicherungsstands, die zugeordnete
Wiederherstellungsprüfung und die endgültige Releasefreigabe Bestandteil der
Produktübergabe. Diese Nachweise sind keine zusätzlichen Softwarefunktionen.

## 6. Entscheidungen aus dem Kundengespräch

Besprechung am: ____________________

Teilnehmer: ________________________

| Paket | Festzuhaltende Entscheidung |
| --- | --- |
| N01 - Erkennung | Gewünschte Fälle, Warnhinweise und kontrollierte Wiederholung festlegen. |
| N02 - Startfestigkeit | Priorität und gewünschtes Wartungs-/Prüffenster festlegen. |
| N03 - Vorschau | Variante A oder B und Umfang der Browseranzeige auswählen. |
| N04 - Wiederkehrende Muster | Geeignete Beispiele und Art der Vorlagenfreigabe abstimmen. |
| N05 - Hilfe/Produktinfo | Umfang und Priorität festlegen. |
| N06 - Hinweis kopieren | Gewünschte Angaben und Priorität festlegen. |

Für ausgewählte Pakete werden Freigabe, Verantwortlicher und Zieltermin getrennt
festgehalten. Der vorliegende Entwurf allein startet keine Umsetzung.
