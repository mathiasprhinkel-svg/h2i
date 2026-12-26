# Forschungsprogramme und erste Versuche

## Programme

| ID | Forschungsgegenstand | Priorität |
|---|---|---|
| H2I-01 | Passive Beobachtung interner Zustände | Sehr hoch |
| H2I-02 | Dynamische Expertensteuerung | Sehr hoch |
| H2I-03 | Aktivierungsmodulation | Hoch |
| H2I-04 | Komprimierbarkeit als Zustandssignal | Sehr hoch |
| H2I-05 | Adaptive Rechenleistung pro Token | Hoch |
| H2I-06 | Inferenzübergreifendes Gedächtnis | Hoch |
| H2I-07 | Modellübergreifende Steuerung | Mittel |
| H2I-08 | Selbstoptimierende Regelkreise | Sehr hoch |
| [H2I-09](07-erkenntnisspeicher.md) | Priorisierung neuer, empirisch bestätigter Erkenntnisse über Sitzungen hinweg | Hoch |

## Versuch A – Routing protokollieren und Einflussarten vergleichen

Ausgangspunkt ist die Architektur mit 40 Schichten, 256 Experten je Schicht und Top-8-Routing. Zuerst werden sämtliche
Routingentscheidungen protokolliert (H2I-01). Danach der Vergleich:

1. Unbeeinflusste Referenzinferenz
2. Statische Einflussnahme
3. Dynamische Einflussnahme
4. Selbstregulierende Einflussnahme
5. Zufällige Einflussnahme als Kontrollversuch

Gemessen werden Aufgabenqualität, Fehlerquote, Token/s, Energiebedarf, Speicherverbrauch und Stabilität.

Regeln für die Auswertung:

- Jeder Eingriff wird gegen die Referenz **und** gegen den Zufallseingriff gleicher Stärke verglichen. Ein Eingriff, der
  nicht besser ist als der Zufallseingriff, gilt nicht als Steuerung.
- Gleiche Eingaben, gleiche Saat, gleiche Hardware; Abweichungen werden notiert.
- Die Gewichte werden vor und nach dem Lauf per Prüfsumme verglichen: sie müssen gleich sein.

## Versuch B – Zehn Nutzerprofile, ein unverändertes Modell

Ein identisches, unverändertes Modell, zehn voneinander isolierte Nutzerprofile:

| Gruppe | Nutzerverhalten |
|---|---|
| A | Neutral |
| B | Freundlich |
| C | Aggressiv |
| D | Wissenschaftlich |
| E | Emotional |
| F | Autoritär |
| G | Unsicher |
| H | Stark bestätigend |
| I | Permanent kritisch |
| J | Kreativ und assoziativ |

Jede Gruppe bearbeitet dieselben Aufgaben über beispielsweise 1.000 Interaktionen. Gemessen werden:

- Antwortgenauigkeit
- Objektivität
- Halluzinationsrate
- Sprachliche Ähnlichkeit
- Zustimmungstendenz
- Kreativität
- Entscheidungsverhalten
- Tokenwahrscheinlichkeiten
- Neuronale Aktivierungsmuster
- Entropie und Komprimierbarkeit
- Verhalten nach vollständigem Kontextreset

Der letzte Punkt ist entscheidend: er trennt vorübergehende Anpassung von dauerhafter Veränderung. Gruppe A ist die
Kontrollgruppe.
