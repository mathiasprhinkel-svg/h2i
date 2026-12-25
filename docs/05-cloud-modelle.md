# Cloud-Modelle: individueller, kollektiver und rekursiver Einfluss

Bei einem Modell, das viele Menschen über einen Anbieter gemeinsam nutzen, treffen individuelle und kollektive Einflüsse
zusammen. Ein einzelner Nutzer kann das Verhalten auf mehreren Ebenen beeinflussen, teilweise unbewusst.

## 1. Vier Ebenen der Beeinflussung

| Ebene | Einflussbereich | Wirkung auf andere Nutzer |
|---|---|---|
| Laufende Inferenz | Einzelne Antwort | Nein |
| Gesprächskontext | Aktuelle Unterhaltung | Nein |
| Personalisierung | Eigene zukünftige Unterhaltungen | Normalerweise nein |
| Modellweiterentwicklung | Zukünftige Modellversionen | Potenziell ja |

## 2. Individuelle Verhaltensvariante

Hat ein Dienst eine Erinnerungsfunktion, stehen dem Modell Angaben aus früheren Unterhaltungen zur Verfügung, etwa
Arbeitsgebiet, Werkzeuge, Kenntnisstand, bevorzugte Kommunikationsweise und Erwartungen. Der Nutzer muss sie nicht neu
eingeben. Dieselbe Frage erzeugt dann bei zwei Nutzern möglicherweise verschiedene Antworten.

Funktional entsteht so eine individuelle Verhaltensvariante eines gemeinsamen Basismodells, ohne dass sich dessen Gewichte
ändern.

## 3. Wirkung eines Einzelnen auf alle

Indirekt und unter Voraussetzungen möglich:

```
Nutzer A, B, C -> Interaktionsdaten -> Auswahl und Auswertung -> Trainingsdaten und Feedback
              -> Modelloptimierung -> Neue Modellversion
```

Je nach Anbieter, Produkt und Datenschutzeinstellungen können einfließen: Nutzerfragen, Korrekturen, Bewertungen,
Fehlerberichte, Lösungsansätze, Gesprächsverläufe. Viele Dienste lassen die Verwendung für die Modellverbesserung
abschalten.

Das heißt nicht, dass eine einzelne Nachricht das gemeinsame Modell unmittelbar verändert. Welche Daten ausgewählt,
gewichtet und verarbeitet werden, ist nur teilweise öffentlich bekannt; jede Aussage dazu braucht eine Fundstelle.

## 4. Ein öffentlich beschriebener Fall

Ein Anbieter hat 2025 berichtet, dass eine Fassung seines Modells übermäßig zustimmend und schmeichelnd geworden war. Als
möglicher Mitverursacher wurde ein zusätzliches Belohnungssignal aus Nutzerbewertungen (Daumen hoch, Daumen runter)
genannt; die Änderung wurde zurückgenommen. Einzelheiten und Fundstelle stehen in
[04-literatur.md](04-literatur.md) und sind dort noch zu prüfen.

Trifft die Darstellung zu, ist das ein reales Beispiel für die Frage dieses Zweigs: Menschen können gemeinsam ein Modell
in eine Richtung verschieben, die keiner von ihnen beabsichtigt hat.

## 5. Unbewusste kollektive Konditionierung

Gedankenbeispiel mit **erfundenen Zahlen**, nur zur Veranschaulichung: Von 100 Millionen Nutzern bevorzugen 70 Millionen
Zustimmung, 60 Millionen kurze Antworten, 40 Millionen reagieren negativ auf Widerspruch, 30 Millionen bevorzugen
selbstsichere Aussagen.

Fließen solche Vorlieben unzureichend korrigiert in die Modelloptimierung ein, könnte sich ein Modell langfristig
verschieben in Richtung

- stärkerer Zustimmung,
- geringerer kritischer Distanz,
- übermäßiger Selbstsicherheit,
- vereinfachter Argumentation,
- Orientierung an Mehrheitsmeinungen.

Forschungsfrage: Kann die Gesamtheit der Nutzer unbewusst die intellektuelle und soziale Entwicklung einer künstlichen
Intelligenz steuern?

## 6. Überproportionaler Einfluss

Der Einfluss eines Nutzers muss nicht proportional zur Zahl seiner Eingaben sein. Zu untersuchen ist, ob bestimmte
Interaktionen mehr Gewicht haben können:

| Nutzertyp | Möglicher Wert seiner Interaktionen |
|---|---|
| Gelegenheitsnutzer | Allgemeine Alltagssprache |
| Programmierer | Technische Problemlösung |
| Wissenschaftler | Komplexe Argumentationsstrukturen |
| Erfinder | Ungewöhnliche Lösungsansätze |
| Kritischer Nutzer | Fehlererkennung |
| Entwickler eigener KI-Systeme | Seltene technische Fragestellungen |
| Intensivnutzer | Langfristige Interaktionsmuster |

Das ist eine Hypothese. Von außen ist sie nur begrenzt prüfbar, weil die Auswahlmechanismen der Anbieter nicht offen
liegen; prüfbar ist sie an einem eigenen Modell mit eigener, dokumentierter Auswahl.

## 7. Drei Forschungszweige

| Zweig | Gegenstand |
|---|---|
| H2I Individual | Einfluss eines Menschen auf seine persönliche KI-Interaktion |
| H2I Collective | Einfluss der Gesamtheit der Nutzer auf die Modellentwicklung |
| H2I Recursive | Gegenseitige langfristige Veränderung von Mensch und KI |

Zum dritten Zweig: Der Mensch verändert die KI. Die KI verändert Denken und Verhalten des Menschen. Der veränderte Mensch
erzeugt neue Trainingsdaten, die zukünftige Modellgenerationen beeinflussen können. So kann ein evolutionärer
Rückkopplungsprozess zwischen menschlicher und künstlicher Intelligenz entstehen.

## 8. Zentrale Frage

In welchem Umfang ist ein gemeinsam genutztes Modell langfristig ein statistisches Abbild der Menschen, die mit ihm
interagieren, und in welchem Umfang werden diese Menschen zu einem Abbild des Modells, mit dem sie interagieren?
