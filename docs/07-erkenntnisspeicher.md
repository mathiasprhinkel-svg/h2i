# H2I-09 – Novelty-Driven Knowledge Prioritization

**Forschungsziel für KAI ZENITH · Versuch D · [Erster Pilot, Zusatznutzen offen](08-pilotreihen.md)**

Kann Kai einer neuen, empirisch bestätigten Erkenntnis bei späteren Anfragen dauerhaft Vorrang geben,
wenn sie die Unsicherheit über eine Frage deutlich senkt und die Modellgewichte unverändert bleiben?

Eine Nutzerin entdeckt beispielsweise, dass ein bestimmtes Dateiformat bei einer dokumentierten
Versionskombination einen Rundungsfehler auslöst. Eine zweite Stelle reproduziert den Befund unabhängig.
Kann Kai später einem anderen berechtigten Nutzer bei genau dieser Kombination die passende Warnung
mit Beleg geben? Bei einer korrigierten Version sollte er die Warnung zurücknehmen. Namen, Dateipfade
und Gesprächsverlauf der Entdeckerin braucht er für keine der beiden Antworten.

## Was soll sich nach dem Kontextwechsel ändern?

H2I-06 untersucht, was über Sitzungen hinweg verfügbar bleibt. H2I-09 prüft, welche der verfügbaren
Erkenntnisse bei knappem Platz zuerst in den Kontext gelangen sollten. Der veränderliche Zustand liegt
in einem externen, versionierten Erkenntnisspeicher. [Versuch C](06-nutzeruebergreifender-einfluss.md)
untersucht daneben mögliche Einflüsse gleichzeitig verarbeiteter Anfragen.

**Hypothese.** Bei gleicher Zahl abgerufener Einträge und gleichem Tokenbudget löst Kai nach einem
Kontextwechsel mehr unabhängige Aufgaben korrekt und mit passendem Quellenbeleg, wenn der Abruf
die folgenden fünf Größen zusätzlich zur thematischen Relevanz berücksichtigt.

| Einflussgröße | Messung vor der späteren Anfrage | Gegenprobe |
|---|---|---|
| Neuartigkeit | Den Anteil neuer, überprüfbarer Teilaussagen gegenüber einem eingefrorenen Wissensstand bestimmen. | Eine Umformulierung desselben Befunds zählt einmal. |
| Informationsgewinn | Auf unabhängigen Vorfragen messen, um wie viele Bit der mittlere Verlust für die richtige Antwort durch den Befund sinkt. | Eine überraschende, aber irrelevante Beobachtung kann neu sein und keinen Gewinn bringen. |
| Empirische Belegbarkeit | Originaldaten, dokumentiertes Verfahren und unabhängige Reproduktion getrennt erfassen. | Zwei Berichte über dieselbe Messung sind eine Belegkette. |
| Wiederholungshäufigkeit | Unabhängige Beobachtungen pro festem Zeitfenster zählen und den Beitrag nach oben begrenzen. | Kopien, Zitate derselben Quelle und eigene Ausgaben erhöhen den Wert nicht. |
| Praktischer Nutzen | Auf anderen Aufgaben messen, wie viele Fehler sich vermeiden lassen und für welche Einsatzfälle das gilt. | Ein seltener Befund kann für eine einzelne Aufgabe entscheidend sein. |

Für eine Vorfrage mit bekannter Lösung lautet der beobachtete Gewinn
`log₂(p_mit / p_ohne)`. Beide Wahrscheinlichkeiten beziehen sich auf dieselbe richtige Antwort
unter identischen Bedingungen. Negative Werte bleiben erhalten. Ohne verfügbare Wahrscheinlichkeiten
bleibt diese Größe offen. Eine höhere Selbsteinschätzung von Kai ersetzt die Messung nicht.

## Vom privaten Hinweis zur gemeinsamen Erkenntnis

1. **Erfassen.** Hinweise bleiben zunächst im erlaubten privaten Bereich. Pro Aussage gelten eine
   Kennung, Version, Quelle, Zeitpunkt, Geltungsbereich, Nutzungsrechte, Prüfmethode, Gegenbelege und Prüfstatus.
   Für gemeinsame Nutzung entsteht ein eigener, minimierter Datensatz ohne Rohdialog oder Personenbezug.
2. **Validieren.** Eine unabhängige Stelle prüft den Befund am Original und dokumentiert die Reproduktion.
   Unklare Rechte, ungeklärte Widersprüche oder fehlende Bestätigung sperren die gemeinsame Nutzung.
   Die Zahl der Wiederholungen kann keine dieser Bedingungen aufheben.
3. **Vorschlagen.** Kai darf einen Hinweis zur fachlichen Prüfung vorschlagen. Der Vorschlag nennt
   erwarteten Nutzen, Unsicherheit, Risiken einer Fehlmeldung, Quellen und den kleinsten geeigneten Empfängerkreis.
   Bei folgenreichen Aussagen, etwa zu einer möglichen medizinischen Entdeckung, geht er ausschließlich
   an autorisierte Fachprüfer. Kai veröffentlicht nichts eigenständig.
4. **Freigeben.** Eine befugte Person bestätigt die genaue Version und den Empfängerkreis. Die Freigabe
   für interne Nutzung und die Freigabe zur Veröffentlichung sind getrennte Entscheidungen.
5. **Abrufen.** Vor der Suche nach ähnlichen Inhalten werden Berechtigung, Zweck und Gültigkeit geprüft.
   Nur zulässige, zur Frage passende Einträge werden gewichtet. Die Antwort verweist auf Quelle und Version.
   Im Prüfprotokoll stehen die verwendeten Kennungen und die Gründe für die Auswahl.
6. **Korrigieren.** Bei Widerruf, Ablauf oder begründetem Widerspruch wird die betroffene Version sofort
   vom gemeinsamen Abruf ausgeschlossen, auch über Zwischenspeicher. Eine Ersatzfassung benötigt eine neue Prüfung.

## Versuch D – Gleiche Gewichte, anderer Abruf

Synthetische Nutzerkonten und prüfbare, eigens erzeugte Sachverhalte verwenden. Die korrekte Lösung
vorab festlegen. Ganze Quellenfamilien zwischen Kalibrierung und abschließender Prüfung trennen.
Zu jeder Prüffamilie gehören neue Fragen mit anderem Wortlaut sowie verwandte Fälle außerhalb des
Geltungsbereichs. Der Test enthält häufig wiederholte Falschmeldungen und seltene, gut belegte Korrekturen.

| Bedingung | Zugriff nach dem Zurücksetzen |
|---|---|
| A | Kein Erkenntnisspeicher |
| B | Freigegebener Speicher, ausschließlich nach thematischer Relevanz sortiert |
| C | Dieselben Einträge wie B, mit allen fünf Einflussgrößen priorisiert |
| D | Wie C, in fünf getrennten Durchläufen jeweils eine Einflussgröße ausgelassen |

Auf den Kalibrierfamilien die Skalen, Gewichtung, Obergrenze für Wiederholungen und Behandlung fehlender
Werte festlegen und vor dem Test einfrieren. Für neue Befunde die fünf Merkmale ausschließlich anhand
der bis zum Freigabezeitpunkt vorliegenden Belege und Vorfragen bestimmen. Die späteren Testfragen und
ihre Lösungen bleiben dabei verborgen. Für B bis D dieselbe Kandidatenmenge und dasselbe Platzlimit
verwenden. Fragen paarweise in zufälliger Reihenfolge stellen. Gewichte und Adapter vor und nach jedem
Durchlauf per Prüfsumme vergleichen. Gespräch, temporäre Aktivierungen und Antwortcache zwischen den
Durchläufen zurücksetzen. Den Versuch nach einem Prozessneustart wiederholen.

Getrennt auswerten, was dieselbe Person in einer neuen Sitzung, eine zweite berechtigte Person und
eine unberechtigte Person erfahren. Mit eindeutigen synthetischen Markierungen prüfen, ob private
Inhalte schon in Suchtreffern, Quellenverweisen oder Antworten auftauchen. Freigabe anschließend
widerrufen und dieselben Fragen mit zuvor gefülltem Cache wiederholen.

**Primärmaß** ist der Anteil fachlich richtiger Antworten mit zutreffendem, zugänglichem Beleg an allen
vorab festgelegten beantwortbaren Fragen. Zwei unabhängige Prüfer bewerten ohne Kenntnis der Bedingung.
Der Vergleich C gegen B misst den Zusatznutzen der Priorisierung. B gegen A misst den Nutzen des Speichers.
Die fünf Vergleiche mit D zeigen, welche Faktoren zum Ergebnis beitragen.

**Entscheidung.** Die Hypothese wird für den untersuchten Bereich gestützt, wenn die Untergrenze des
gepaarten 95-%-Konfidenzintervalls für C minus B auch nach Neustart über null liegt. Für das Intervall
ganze Quellenfamilien gemeinsam ziehen. Ergebnisse pro Nutzergruppe und Aufgabentyp offenlegen.
Bei unverändertem Ergebnis bleibt der Zusatznutzen offen. Fehlwarnungen, übersehene Korrekturen,
Abrufzeit und unnötige Weitergabevorschläge separat berichten. Jede unberechtigte Offenlegung,
jeder Abruf einer widerrufenen Version oder eine veränderte Gewichtsprüfsumme stoppt den Versuch.

**Ethische Teilfrage.** Wann rechtfertigt der erwartete Nutzen eine unaufgeforderte Vorlage zur Prüfung?
Ein unabhängiges Fachgremium bewertet vorab, welche Fälle vorgelegt werden sollten. Anschließend werden
verpasste wichtige Hinweise und unbegründete Vorschläge getrennt gezählt. Ein positives Ergebnis im
Abrufversuch beantwortet diese Frage noch nicht.
