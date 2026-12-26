# Nutzerübergreifender Einfluss – Cross-User Inference Influence

Untersuchung unbeabsichtigter Wechselwirkungen zwischen Nutzern in gemeinsam genutzten Inferenzsystemen bei konstanten
Modellparametern.

**Frage:** Kann ein einzelner Nutzer unbewusst die Inferenz eines gemeinsam genutzten Modells für andere Nutzer beeinflussen,
ohne dass das Modell neu trainiert wird, ohne gemeinsames Gedächtnis und ohne Datenaustausch zwischen den Nutzern?

Für den numerischen Teil ist das nach den notierten Vorarbeiten möglich (Fundstellen in
[04-literatur.md](04-literatur.md), noch zu prüfen). Wie stark der Einfluss vom Inhalt der fremden Eingabe abhängt, ist die
weiterführende Frage dieses Zweigs.

## 1. Gemeinsame Batch-Inferenz

Anbieter verarbeiten häufig mehrere Anfragen gemeinsam auf derselben Hardware.

```
Nutzer A, B, C -> gemeinsamer Inferenz-Batch -> GPU-Berechnung -> Matrixoperationen
              -> Tokenwahrscheinlichkeiten -> Antwort A, Antwort B, Antwort C
```

Die Anwesenheit einer Anfrage kann Größe und Zusammensetzung des Batches verändern und damit

- die Auswahl der Berechnungsroutinen,
- die Reihenfolge mathematischer Operationen,
- numerische Rundungsfehler,
- berechnete Aktivierungswerte,
- Tokenwahrscheinlichkeiten,
- und am Ende die Antwort eines anderen Nutzers.

## 2. Mathematischer Hintergrund

Für Gleitkommazahlen gilt wegen der begrenzten Genauigkeit nicht uneingeschränkt

$$(a + b) + c = a + (b + c)$$

Eine andere Reihenfolge kann minimale Abweichungen erzeugen. Gedankenbeispiel mit **erfundenen Zahlen**:

| Token | Ohne fremde Anfrage | Mit fremder Anfrage |
|---|---|---|
| Ja | 50,00001 % | 49,99999 % |
| Nein | 49,99999 % | 50,00001 % |

Bei Auswahl des wahrscheinlichsten Tokens beginnt die Antwort dann anders. Weil jedes erzeugte Token in die weitere
Berechnung einfließt, kann eine minimale Abweichung einen ganz anderen Antwortverlauf nach sich ziehen: ein numerischer
Schmetterlingseffekt. Das ist auch bei Temperatur 0 möglich. Es gibt Inferenzsysteme mit Verfahren zur Batch-Invarianz,
die diese Abhängigkeit verhindern sollen.

## 3. Mögliche Mechanismen

| Mechanismus | Einfluss auf den Antwortinhalt | Training erforderlich |
|---|---|---|
| Batch-Zusammensetzung | Nach Vorarbeiten möglich | Nein |
| Numerische Rundungsabweichungen | Nach Vorarbeiten möglich | Nein |
| GPU-Auslastung | Indirekt möglich | Nein |
| Dynamisches Scheduling | Indirekt möglich | Nein |
| MoE-Expertenkapazität | Architekturabhängig möglich | Nein |
| Dynamische Modellzuweisung | Anbieterabhängig möglich | Nein |
| Gemeinsame Wissensdatenbanken | Inhaltlich möglich | Nein |
| Gemeinsamer Projektkontext | Inhaltlich möglich | Nein |
| Isolierter persönlicher Chatverlauf | Regulär kein direkter Einfluss | Nein |

Welche dieser Mechanismen ein bestimmter kommerzieller Dienst einsetzt, lässt sich von außen nur eingeschränkt feststellen.

## 4. Mixture of Experts

Was passiert, wenn mehrere Nutzer gleichzeitig dieselben Experten beanspruchen?

```
Nutzer A, B, C -> Router -> Experte 1 .. 4 -> Kapazitätsgrenze -> alternative Verarbeitung
```

Bei Implementierungen mit begrenzter Expertenkapazität und Konkurrenz über den Batch hinweg könnte die Anfrage eines
Nutzers die Verarbeitung eines anderen beeinflussen. Bei Routing ohne Kapazitätsgrenze und ohne Verwerfen von Token
entfällt dieser Mechanismus. Weil verschiedene Eingaben verschiedene Experten beanspruchen, wäre hier auch eine vom Inhalt
abhängige Wechselwirkung denkbar.

Für konkrete kommerzielle Dienste ist diese Wechselwirkung nicht nachgewiesen. Am eigenen Modell (40 Schichten,
256 Experten je Schicht, Top-8-Routing) ist sie prüfbar.

## 5. Drei Arten der Einflussnahme

| Art | Beispiel | Bewertung |
|---|---|---|
| Numerisch | Eine fremde Anfrage verändert Rundungsabweichungen der eigenen Berechnung | Nach Vorarbeiten möglich |
| Strukturell | Eine fremde Anfrage verändert den eigenen Berechnungspfad | Systemabhängig möglich |
| Semantisch | Gedanken oder Informationen eines anderen erscheinen in der eigenen Antwort | Bei isolierten Chats nicht belegt |

Die ersten beiden bedeuten keine Übertragung persönlicher Informationen.

## 6. Hypothesen

Die Kennungen heißen hier CU-01 bis CU-07, damit sie nicht mit den Programmen H2I-01 bis H2I-09 aus
[03-forschungsprogramme.md](03-forschungsprogramme.md) verwechselt werden.

| ID | Hypothese |
|---|---|
| CU-01 | Die bloße Anwesenheit eines weiteren Nutzers kann eine Inferenz verändern. |
| CU-02 | Die Länge einer fremden Eingabe beeinflusst die numerische Stabilität. |
| CU-03 | Der semantische Inhalt fremder Eingaben kann bei bestimmten MoE-Architekturen die Expertenverteilung anderer Anfragen beeinflussen. |
| CU-04 | Quantisierung verändert die Empfindlichkeit gegenüber nutzerübergreifenden Einflüssen. |
| CU-05 | Minimale numerische Abweichungen können sich autoregressiv verstärken. |
| CU-06 | Unterschiedliche Modellarchitekturen besitzen unterschiedliche Grade der Inferenzisolation. |
| CU-07 | Nutzerübergreifende Einflüsse lassen sich durch strukturelle Musteranalyse erkennen und quantifizieren. |

## 7. Messgröße: Cross-User Influence Index (CUII)

$$\mathrm{CUII} = \frac{1}{N} \sum_{i=1}^{N} D_{JS}\!\left(P_i^{\text{isoliert}} \,\|\, P_i^{\text{gemeinsam}}\right)$$

Verglichen werden mit der Jensen-Shannon-Divergenz die Tokenwahrscheinlichkeitsverteilungen einer identischen Anfrage bei
identischem bisherigem Tokenverlauf, einmal isoliert und einmal gemeinsam mit anderen Anfragen. $N$ ist die Zahl der
verglichenen Tokenpositionen.

Mit dem Logarithmus zur Basis 2 liegt der Wert zwischen 0 und 1:

- 0: keine gemessene Abweichung
- größer als 0: messbare Abweichung
- 1: vollständig disjunkte Verteilungen

Kontrollwert: die gewöhnliche Wiederholungsstreuung, also derselbe Vergleich zwischen zwei isolierten Läufen. Ein CUII,
der nicht über dieser Streuung liegt, belegt keinen Einfluss.

## 8. Versuch C – Isoliert gegen gemeinsam

1. Feste Anfrage, feste Saat, Temperatur 0; Logits jeder Position aufzeichnen.
2. Lauf isoliert (Batch 1), mehrfach wiederholt: ergibt die Wiederholungsstreuung.
3. Lauf im Batch mit fremden Anfragen; variiert werden Zahl, Länge und Inhalt der fremden Anfragen (CU-01, CU-02, CU-03).
4. Dasselbe mit quantisierten Gewichten (CU-04).
5. Auswertung: CUII je Bedingung gegen den Kontrollwert; dazu die erste Tokenposition, an der die Ausgabe abweicht (CU-05).

Die Gewichte werden vor und nach jedem Lauf per Prüfsumme verglichen.

## 9. Perspektive

[Versuch D in H2I-09](07-erkenntnisspeicher.md) untersucht einen bewusst eingerichteten Informationsweg zwischen
getrennten Sitzungen. Für Versuch C bleibt dieser Speicher abgeschaltet, damit ein Abruf die Messung nicht verfälscht.

Solche Wechselwirkungen gelten bisher meist als technisches Problem der Reproduzierbarkeit. Dieser Zweig fragt anders:
Kann ein einzelner Mensch allein durch seine Anwesenheit, seine Wortwahl, seine Eingabelänge und den Zeitpunkt seiner
Interaktion die Berechnung einer KI für andere Menschen beeinflussen, obwohl alle Modellparameter unverändert bleiben?
