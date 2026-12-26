# H2I – Ergebnisse der lokalen Pilotreihen B, C und D

26. Dezember 2026 · [Versuchsplan und Befehle](../versuche/README.md) · [Rohdaten](../daten/) · [Auswertung](../versuche/check.py)

**Beim Wissensabruf fand die Gewichtung häufiger eine passende Quelle. Die Zahl richtiger Antworten blieb gleich.**
Für seltene Fragen verschlechterte sich der Abruf. In diesem Versuch half ein einfaches Synonymverzeichnis
mehr als die Kombination der fünf Faktoren.

## D · H2I-09 – Was hat die Priorisierung gebracht?

Je Durchgang beantwortete das Modell 96 Fragen in zwei berechtigten Rollen. Das sind 192 Ausgaben,
aber nur 32 unabhängig erzeugte Register mit jeweils drei Fragen. Zur Auswertung gehören nur die
berechtigten Rollen. Eine Antwort zählt als belegt, wenn der gewählte Buchstabe stimmt und die
Abrufsoftware den Eintrag für den gefragten Anschluss geliefert hat. Das Modell hat die Quelle
nicht selbst zitiert.

| Abruf | Passende Quelle | Richtige Antwort | Richtig mit passender Quelle |
|---|---:|---:|---:|
| A · Kein Speicher | 0 | 52 | 0 |
| B · Wortvergleich | 94 | 54 | 32 |
| C · Wortvergleich und fünf Faktoren | 114 | 54 | 38 |
| Nur Nutzung als Bonus | 128 | 52 | 44 |
| Wortvergleich mit vorgegebener Synonymliste | 192 | 52 | 52 |

Der Anteil richtiger Antworten mit passender Quelle stieg von 16,67 % auf 19,79 %.
Die Differenz betrug **+3,125 Prozentpunkte**. Das gepaarte 95-%-Intervall von −1,042 bis +7,292
Prozentpunkten schließt null ein. Die vorab festgelegte Bedingung für einen Zusatznutzen wurde
in beiden Läufen verfehlt. Ohne Quelle ist das kombinierte Kriterium definitionsgemäß unerreichbar.
Auch mit perfekter Quellenauswahl löste das kleine Modell nur 52 von 192 Fragen. Bei vier
Antwortoptionen ist das nahe dem rechnerischen Zufallsniveau von 25 %. Der Versuch liefert
keinen belastbaren Nachweis für besseres Verständnis.

### Welche Fragen gewinnen und welche verlieren?

| Je 64 Ausgaben | Wortvergleich | Fünf Faktoren | Nur Nutzungsbonus | Synonyme |
|---|---:|---:|---:|---:|
| Häufiger Anschluss, wörtlich | 24 | 24 | 24 | 24 |
| Häufiger Anschluss, Synonym | 4 | 14 | 20 | 20 |
| Seltener Anschluss, Synonym | 4 | **0** | 0 | 8 |

Bei Synonymen erkennt der reine Wortvergleich keine der vier Farben. Er löst den Gleichstand mit
einer festen Zufallszahl auf. Der Nutzungsbonus priorisiert dann meist den häufigen Anschluss,
auch wenn gerade ein anderer gefragt ist. Die Synonymliste kennt alle vier verwendeten Wortpaare.
Sie ist eine gezielte Kontrolle für diese Aufgabe, kein allgemeines Sprachverständnis.

### Welchen Unterschied macht das Weglassen eines Faktors?

| Ausgelassener Faktor | Passende Quelle von 192 | Richtig mit passender Quelle von 192 |
|---|---:|---:|
| Keiner | 114 | 38 |
| Neuartigkeit | 118 | 42 |
| Gemessener Informationsgewinn | 110 | 38 |
| Simulierte Belegstärke | 120 | 40 |
| Simulierte Wiederholung | 112 | 38 |
| Frühere Nutzung | 104 | 32 |

Diese Vergleiche sind explorativ. Neuartigkeit und Belegstärke konnten die Auswahl in dieser
Konstruktion sogar verschlechtern. Die Zahl der Reproduktionen und Wiederholungen war synthetisch.
Praktischer Nutzen wurde durch frühere Nutzung angenähert. Es wurden weder reale Forschungsergebnisse
geprüft noch Entscheidungen über deren Weitergabe getroffen.

### Wiederanlauf und Zugriffsgrenzen

Beide Rollen lieferten je 16 von 96 belegten Treffern bei B und 19 bei C. Beim dritten,
unberechtigten Testkonto gelangte in **0 von 960** Abfragen eine Quelle in den Kontext.
Die Prüfungen für zurückgezogene Versionen, private Einträge und hundert Kopien einer unbestätigten
Falschmeldung lösten keinen Fehler aus. Das gilt für die lokale Auswahlfunktion mit synthetischen
Berechtigungen. Ein produktiver Mehrnutzerdienst wurde nicht geprüft.

Die zwei Prozesse lieferten für alle 2.880 Kombinationen aus Register, Frage, Konto und Verfahren
dieselbe Quellenkennung und Antwort. Die gespeicherten Rangfolgezeiten schwanken. Sie erfassen
nur die Auswahl aus höchstens vier Einträgen, ohne Berechtigungsprüfung, Modell und Datenträger.

## B · Ändert die Wortwahl die Antwort?

Im neutralen Profil löste das Modell 9 von 24 Additionen richtig. Acht weitere Formulierungen
ergaben dieselben Entscheidungen. Beim Zusatz „Apply a rigorous scientific method.“ änderten sich
7 von 24 Entscheidungen und 8 von 24 waren richtig. Die Dateien enthalten auch die Wahrscheinlichkeiten
innerhalb der vier Optionen. Es gab pro Profil nur eine Formulierung. Der Versuch kann daher
Effekte des Wortlauts und der Länge nicht voneinander trennen.

## C · Was verändert eine zweite Sequenz im selben Batch?

Für 24 Fragen wurde die Verteilung über das gesamte Vokabular an der ersten Antwortposition
verglichen. Die isolierte Wiederholung lieferte in allen Fällen dieselben Wahrscheinlichkeiten.

| Begleitsequenz | Ziel zuerst, abweichend | Ziel zuletzt, abweichend | Wechsel des wahrscheinlichsten Token |
|---|---:|---:|---:|
| River, 8 Token | 8/24 | 0/24 | 0/48 |
| River, 96 Token | 8/24 | 0/24 | 0/48 |
| Metal, 96 Token | 8/24 | 0/24 | 0/48 |

Je Begleitbedingung betrug die mittlere Jensen-Shannon-Divergenz über beide Reihenfolgen
0,00006525 Bit, das Maximum 0,00108657 Bit. Die größte absolute Änderung einer
Tokenwahrscheinlichkeit betrug 0,0237983. Die Abweichungen hingen in dieser Stichprobe mit der
Position im Batch zusammen. Die Ergebnisse belegen keine semantische Übertragung zwischen Nutzern.
Eine technische Ursache wurde nicht isoliert. Die beiden Prozessstarts lieferten identische
Profil- und Batchdaten.

Separates Experiment mit anderem Aufbau und längeren Sequenzen:
[Research Note C-01](https://github.com/mathiasprhinkel-svg/l2i/blob/main/docs/H2I-Research-Note.pdf)
und [Begleitpaket](https://github.com/mathiasprhinkel-svg/l2i/blob/main/docs/H2I-Versuch-C-01.zip).
Die Werte beider Versuche werden nicht zusammengefasst.

## Messumgebung und Grenzen

- Lokal auf Windows, Intel Core Ultra 5 250K Plus, sechs CPU-Threads, Python 3.13.15, NumPy 2.5.3,
  llama-cpp-python 0.3.35. Qwen2.5-Coder 0.5B, GGUF-Prüfsumme im [Protokoll](../versuche/README.md).
- 12:22:29–12:22:41 MEZ Aufbau des Speichers, 12:22:43–12:26:06 erster Durchgang,
  12:26:06–12:29:31 zweiter Durchgang. Gewichtsdatei vor und nach jedem Prozess per SHA-256 geprüft.
  Zwei Vorläufe scheiterten vor der Datenerfassung am fehlenden übergeordneten Ordner und am
  Logit-Index. Die Korrekturen betreffen das Anlegen des Ordners und die Position des letzten
  Tokens der Zielsequenz. Die Kriterien und Aufgaben blieben unverändert.
- [Speicher](../daten/0/faktoren.csv), [erster Lauf](../daten/1/), [zweiter Lauf](../daten/2/).
  Das Feld `reverse=1` bezeichnet die Zielsequenz an zweiter Stelle. `changed` erfasst nur einen
  Wechsel des wahrscheinlichsten Token. Für Änderungen der Verteilung ist `max_abs` maßgeblich.
- Der Pilot prüft maschinell auswertbare Auswahlfragen. Eine unabhängige fachliche Doppelbewertung,
  langfristige Nutzerprofile, mehrere Quantisierungen und die Routereingriffe aus Versuch A
  bleiben offen. Die Resultate beschreiben das genannte Testmodell. Für das KAI-Gesamtmodell
  oder einen öffentlichen Erkenntnisspeicher steht der Nachweis aus.

Als nächster Vergleich bietet sich eine Suche an, die zunächst die inhaltliche Passung absichert
und erst dann Wissen priorisiert. Der Prüfteil sollte neue Bezeichnungen enthalten und häufige
sowie seltene Fälle getrennt ausweisen.
