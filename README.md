# H2I – How to Influence Inference

Forschungszweig von KAI ZENITH.

**Autoren:** Mathias P.R. Hinkel und Kai Zenith

<p align="center">
  <a href="assets/H2I-ShapeAI.png"><img src="assets/H2I-ShapeAI.png" width="48%" alt="H2I Research: How do your words shape AI? Leuchtender Fingerabdruck über einem Netz aus Knoten"></a>
  <a href="assets/H2I-Research.png"><img src="assets/H2I-Research.png" width="48%" alt="H2I Research: Wenn Sprache unser Denken formt und unser Denken künstliche Intelligenz erschafft, dann ist die Wahl der Sprache bereits eine Entscheidung über die Architektur der Intelligenz."></a>
</p>

## Forschungsfrage

Wie lässt sich der laufende Inferenzprozess eines neuronalen Netzes gezielt beeinflussen, ohne dessen trainierte Gewichte
dauerhaft zu verändern?

Dazu gehört eine zweite, allgemeinere Frage, die jedes interaktive KI-System betrifft:

Wie verändert ein Mensch durch seine bloße Interaktion das Verhalten und die Informationsverarbeitung einer künstlichen
Intelligenz, ohne diese Veränderung bewusst zu beabsichtigen?

## Stand

Dieses Repository enthält bisher das Forschungsprogramm: Fragen, Hypothesen, Messgrößen und Versuchsaufbauten.
Es enthält **keine Messergebnisse**. Jede Aussage in den Dokumenten ist eine Hypothese, bis ein Versuch sie belegt oder
widerlegt; Ergebnisse werden mit Aufbau, Rohdaten und Kontrollversuch abgelegt.

## Inhalt

| Dokument | Gegenstand |
|---|---|
| [docs/01-inferenzsteuerung.md](docs/01-inferenzsteuerung.md) | Eingriffsebenen, mathematischer Grundansatz, Steuerungsinstanz, Verbindung mit UDiSCo und UDS7 |
| [docs/02-mensch-und-inferenz.md](docs/02-mensch-und-inferenz.md) | Unbewusster Einfluss des Menschen, Rückkopplung, Hypothesen H1 bis H8 |
| [docs/03-forschungsprogramme.md](docs/03-forschungsprogramme.md) | Programme H2I-01 bis H2I-09 und Versuche A und B |
| [H2I-09 – Priorisierung neuer Erkenntnisse](docs/07-erkenntnisspeicher.md) | Versuch D zu Informationsgewinn, unabhängiger Bestätigung und kontrollierter Weitergabe |
| [docs/04-literatur.md](docs/04-literatur.md) | Vorarbeiten, die zu prüfen sind, und offene Fragen zur Neuheit |
| [docs/05-cloud-modelle.md](docs/05-cloud-modelle.md) | Gemeinsam genutzte Modelle: Zweige Individual, Collective und Recursive |
| [docs/06-nutzeruebergreifender-einfluss.md](docs/06-nutzeruebergreifender-einfluss.md) | Einfluss eines Nutzers auf die Inferenz anderer bei unveränderten Gewichten; Messgröße CUII |

## Langfristiges Ziel

Eine programmierbare Inferenzsteuerung, mit der dasselbe trainierte Modell zur Laufzeit unterschiedliche Fähigkeiten,
Verarbeitungsstrategien und Ressourcenprofile ausprägen kann.
