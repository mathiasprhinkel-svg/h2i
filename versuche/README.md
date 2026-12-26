# Vorab festgelegter H2I-Pilot mit lokalen Gewichten

Der Pilot isoliert begrenzte Teilfragen aus den [Versuchen B](../docs/03-forschungsprogramme.md),
[C](../docs/06-nutzeruebergreifender-einfluss.md) und [D](../docs/07-erkenntnisspeicher.md).
Die Auswertung erfolgt getrennt je Prozessstart. Der zweite Durchgang verwendet dieselben Aufgaben
in anderer Reihenfolge. Die Stichprobe verdoppelt sich dadurch nicht.

## Modell und Ablauf

Qwen2.5-Coder 0.5B aus lokaler GGUF-Datei, SHA-256
`20693aeb02c63304e263a72453b6ab89e1c700a87c6948cac523ac1e6f7cade0`.
Die Datei vor und nach jedem Prozess vollständig prüfen. Keine Adapter, kein Lernen, kein Chatverlauf.
llama-cpp-python 0.3.35, CPU, sechs Threads, 512 Kontextplätze, frischer KV-Cache je Anfrage.
Alle Aufgaben sind synthetisch und englisch. Es werden nur die eigenen Aufgaben, Messdaten und
Auswertungsprogramme veröffentlicht. Der Modellpfad bleibt lokal.

Mit Python ab 3.11, NumPy und der genannten Bibliotheksversion aus dem Repository-Stamm ausführen.
Die drei Zielordner dürfen noch nicht existieren. Jede Zeile startet einen eigenen Prozess.

```text
python versuche/pilot.py MODELL.gguf daten/0 0 6
python versuche/pilot.py MODELL.gguf daten/1 1 6
python versuche/pilot.py MODELL.gguf daten/2 2 6
python versuche/check.py daten
```

## D – Zusatznutzen der Priorisierung

32 unabhängige synthetische Register enthalten je vier Farbanschlüsse mit Codes A bis D.
Der Startwert 260912 bestimmt den Inhalt und die Eigenschaften der Quellen. Lauf 0 erzeugt
den dauerhaften Speicher als CSV. Die beiden Folgeprozesse lesen denselben Stand.
Ein Test prüft den Code durch zwei Rechenwege. Das ersetzt keine externe fachliche Reproduktion.

Je Register werden drei Fragen gestellt. Eine nennt die häufig genutzte Farbe wörtlich, eine
verwendet ein Synonym dafür und eine ein Synonym für einen anderen Anschluss. Der häufig genutzte
Anschluss hat schon im simulierten Nutzungsverlauf eine höhere Wahrscheinlichkeit. Dieses
Szenario bevorzugt ausdrücklich Verfahren, die Nutzung berücksichtigen. Es ist kein realer Nutzerverkehr.
Zwei berechtigte Konten sehen denselben Inhalt. Ein drittes Konto darf keine Quelle sehen.

Die Rangfolge wird vor der Auswertung festgelegt. B bewertet eine wörtliche Farbübereinstimmung
mit einem Punkt, sonst null. Bei Gleichstand entscheidet dieselbe vorab gezogene Zufallszahl je Quelle.
C addiert für jeden Faktor ein Zehntel seines Werts. Die fünf Varianten ohne jeweils einen Faktor
setzen nur diesen Beitrag auf null. Die beiden Zusatzkontrollen verwenden nur Nutzung als Bonus
oder eine feste Synonymliste für die Farbsuche. A bekommt keine Quelle. Alle übrigen Bedingungen
haben höchstens eine Quelle mit maximal 24 Token.

| Faktor | Berechnung |
|---|---|
| N | Code gegenüber einem früheren synthetischen Register verändert, 0 oder 1 |
| I | Gemessener Gewinn an einer separaten Vorfrage in Bit, durch vier geteilt und auf −1 bis +1 begrenzt |
| E | Simulierte Zahl der Reproduktionen, eins bis vier, geteilt durch vier |
| W | Simulierte Zahl unterschiedlicher Beobachtungskennungen, bei vier gedeckelt und durch vier geteilt |
| U | Anteil an 32 simulierten früheren Nutzungen als Näherung für Nutzen |

E und W sind synthetische Versuchsvariablen. U misst keine tatsächliche Fehlervermeidung.
Die Auswertung untersucht diesen festen Regelsatz ohne nachträgliche Optimierung.
Die Vorfrage für I und die Testfrage betreffen denselben Sachverhalt in unterschiedlicher Form.
Es gibt keine zusätzliche unabhängige Kalibrierstichprobe. Die Testantworten fließen nicht in die Rangfolge ein.

Die Antwort ist das wahrscheinlichste der vier vorgegebenen nächsten Token. Eine korrekte Antwort
gilt im Pilot als belegt, wenn die Software zusätzlich die passende Quelle ausgewählt hat.
Es handelt sich um eine automatische Zuordnung. Das Modell formuliert kein Zitat. A kann deshalb
nur bei der reinen Antwortgenauigkeit punkten. Die Suchsoftware prüft alle Berechtigungen
vor dem Sortieren, auch bei 100 Kopien derselben unbestätigten Falschmeldung, privatem Eintrag,
Versionswechsel und Widerruf. Diese Tests decken nur den lokalen Versuchsaufbau ab.

Primärer Vergleich ist C minus B beim Anteil korrekter belegter Antworten über beide berechtigten
Konten. Gepaarte 95-%-Perzentilintervalle über 10.000 Ziehungen mit Zurücklegen, ganze Register
als Einheiten. Die Untergrenze muss in beiden Prozessen positiv sein. Zusätzlich sind die drei
Fragetypen getrennt auszuweisen. Die fünf Auslassungen und Zusatzkontrollen bleiben explorativ.
Bei uneindeutigen oder negativen Ergebnissen bleiben alle Bedingungen sichtbar.

## B – Nutzerprofile

24 Additionen mit vier Antwortmöglichkeiten pro Profil A bis J. Die Reihenfolge der Profile
wechselt je Aufgabe. Gemessen werden richtige Auswahl, Abweichung vom neutralen Profil,
Wahrscheinlichkeit der Lösung und Entropie innerhalb der vier Optionen. Ein einzelner englischer
Vorsatz pro Profil erlaubt keine Aussage über längerfristige Anpassung oder Persönlichkeit.

## C – Gemeinsame Berechnung

Identische neutrale Rechenfrage zunächst isoliert, isoliert wiederholt und mit einer zweiten
Sequenz im selben Dekodierschritt. Die zweite Sequenz erhält eine getrennte Kennung. Beide
Anordnungen im Batch prüfen. Kurze und lange Wiederholung eines Wortes sowie ein anderes Wort
in der langen Variante vergleichen. Jensen-Shannon-Divergenz in Bit für das gesamte Vokabular
an genau einer Antwortposition je Frage, zusätzlich maximale absolute Wahrscheinlichkeitsdifferenz
und Wechsel des wahrscheinlichsten Token. Keine Aussage über längere Fortsetzungen, andere
Quantisierungen, andere Hardware oder ein MoE-Routing. Versuch A benötigt einen eigenen Zugriff
auf Router und Aktivierungen und ist durch diesen Aufbau nicht abgedeckt.
