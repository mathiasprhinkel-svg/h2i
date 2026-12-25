# Inferenzsteuerung

## 1. Eingriffsebenen

| Ebene | Einflussnahme | Forschungsziel |
|---|---|---|
| Input | Prompt und Kontext | Aufgabenverständnis |
| Embedding | Veränderung der Eingabevektoren | Semantische Ausrichtung |
| Attention | Gewichtung von Zusammenhängen | Fokussierung |
| Hidden States | Aktivierungsvektoren verändern | Verhaltenssteuerung |
| MoE-Router | Expertenauswahl beeinflussen | Spezialisierung |
| Rekurrenter Zustand | Interne Zustände modulieren | Gedächtnissteuerung |
| KV-Cache | Kontextinformationen gewichten | Langzeitkohärenz |
| Logits | Tokenwahrscheinlichkeiten verändern | Ausgabesteuerung |
| Sampling | Dynamische Auswahlverfahren | Kreativität und Präzision |
| Feedback | Laufende Ergebnisse zurückführen | Selbstkorrektur |

## 2. Dynamische, selbstregulierende Inferenz

Eine zusätzliche Steuerungsinstanz, der **H2I-Controller**, beobachtet die laufende Inferenz, bewertet ihren Zustand und
verändert gezielt die weitere Verarbeitung.

```
Eingabe -> Neuronales Netzwerk -> Ausgabe
              |        ^
              v        |
   Interne Aktivierungen, MoE-Routing, Tokenwahrscheinlichkeiten
              |        ^
              v        |
        Zustandsbewertung -> Steuerimpuls        (H2I-Controller)
```

Größen, die der Controller laufend auswerten kann:

- Entropie der Tokenverteilung
- Aktivierungsmuster
- Expertenverteilung
- Wiederholungsmuster
- Semantische Abweichungen
- Kontextverlust
- Rechenaufwand
- Speicherverbrauch

## 3. Mathematischer Grundansatz

Eine gewöhnliche Schicht, vereinfacht:

$$h_{l+1} = F_l(h_l, \theta_l)$$

Mit zusätzlicher dynamischer Einflussnahme:

$$h_{l+1} = F_l(h_l, \theta_l) + \alpha_{l,t}\, v_{l,t}$$

| Variable | Bedeutung |
|---|---|
| $h$ | Interner Zustand |
| $\theta$ | Trainierte Modellparameter (bleiben unverändert) |
| $v$ | Steuerungsvektor |
| $\alpha$ | Einflussstärke |
| $l$ | Schicht |
| $t$ | Inferenzschritt |

Die Steuerungsstärke wird dynamisch bestimmt:

$$\alpha_{l,t} = C(H_t, R_t, M_t, G_t)$$

Damit ist eine situationsabhängige Regelung während der laufenden Berechnung möglich. Die Eingangsgrößen des Reglers $C$
(etwa Entropie, Wiederholung, Speicher, Ziel) sind je Versuch festzulegen und zu dokumentieren.

## 4. Verbindung mit UDiSCo und UDS7

| Technologie | Denkbare Funktion |
|---|---|
| UDiSCo | Erkennung wiederkehrender Aktivierungsmuster |
| UDS7 | Verlustfreie Speicherung von Zuständen und Steuerungsprofilen |
| UDS7 Model Loader | Integration der Eingriffe zur Laufzeit |
| KAI ZENITH | Experimentelles neuronales Netzwerk |
| H2I | Dynamische Steuerung der Inferenz |

### Hypothese: Komprimierbarkeit als Zustandssignal

Kann die Komprimierbarkeit interner Aktivierungszustände als Messgröße für die Qualität der laufenden
Informationsverarbeitung dienen?

Zu untersuchen ist, ob sich an strukturellen Veränderungen früh erkennen lässt, wann ein Modell beginnt,

- zu halluzinieren,
- sich zu wiederholen,
- den Kontext zu verlieren,
- in ineffiziente Berechnungsmuster zu geraten.

Das ist eine experimentell zu überprüfende Hypothese. Eine hohe Komprimierbarkeit allein belegt weder Qualität noch
Korrektheit.
