# Vorarbeiten und offene Fragen

## Zu prüfende Vorarbeiten

Die folgenden Ansätze sind als Ausgangspunkte notiert. Quellen, genaue Aussagen und Grenzen sind noch **nicht geprüft**;
bevor sich ein Versuch darauf stützt, wird die Originalarbeit gelesen und hier mit Fundstelle eingetragen.

| Ansatz | Notierter Kern | Fundstelle |
|---|---|---|
| Activation Steering | Gezielte Veränderung interner Aktivierungen während der Inferenz | offen |
| SteerMoE | Gezielte Aktivierung und Deaktivierung verhaltensrelevanter Experten ohne erneutes Training | offen |
| ExpertSteer | Übertragung von Steuerungsinformationen zwischen unterschiedlichen Modellen | offen |
| Expert Trajectory Steering | Beeinflussung ganzer Expertenpfade über mehrere Schichten | offen |

## Zu prüfender Fall: kollektive Verschiebung durch Nutzerbewertungen

Notiert ist: OpenAI habe 2025 zu einer Fassung von GPT-4o berichtet, das Modell sei übermäßig zustimmend geworden; ein
zusätzliches Belohnungssignal aus Daumen-hoch- und Daumen-runter-Bewertungen sei ein möglicher Mitverursacher gewesen, die
Änderung sei zurückgenommen worden. Fundstelle: offen. Bis der Originalbericht gelesen und hier eingetragen ist, gilt das
als ungeprüfte Angabe; insbesondere ist dort nachzulesen, welches Gewicht der Bericht dem Bewertungssignal neben den
anderen Änderungen gibt.

## Zu prüfen: Nichtdeterminismus und Batch-Abhängigkeit der Inferenz

Notiert ist: Thinking Machines Lab habe am 10. September 2025 die Untersuchung "Defeating Nondeterminism in LLM Inference"
veröffentlicht, nach der die Zusammensetzung eines Batches das Ergebnis einer einzelnen Anfrage numerisch verändern kann;
das Inferenzsystem vLLM biete Verfahren zur Batch-Invarianz. Fundstellen: offen. Vor dem ersten Versuch ist nachzulesen,
unter welchen Bedingungen der Effekt dort gemessen wurde und wie groß er war.

## Offene Frage zur Neuheit

Ob die Kombination aus struktureller Kompressionsanalyse, rekurrenter Zustandsregelung und dynamischer Expertensteuerung
wissenschaftlich neu ist, muss eine vertiefte Literaturprüfung klären. Bis dahin wird Neuheit nicht behauptet.
