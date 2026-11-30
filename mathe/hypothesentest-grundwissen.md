---
pagetitle: Hypothesentest – Grundwissen
---

# Mathe LK – Hypothesentest: Grundwissen für den Einstieg

Vorbereitung auf die Stunde am 01.12.2026. Alle Zahlen im Beispiel sind nachgerechnet (Binomialverteilung, exakt).

---

## 1. Die Idee in einem Satz

Jemand **behauptet** etwas über eine Wahrscheinlichkeit p (z. B. „das Medikament wirkt bei 60 %“). Mit einer **Stichprobe** prüft man, ob das Ergebnis so stark von der Behauptung abweicht, dass man sie **ablehnen** sollte.

**Vergleich: Gericht**

- Der Angeklagte gilt als **unschuldig**, bis die Beweise klar dagegen sprechen. Das ist die **Nullhypothese H₀**.
- Verurteilt wird nur bei **starken Beweisen**. Dann wird H₀ verworfen, man entscheidet sich für **H₁**.
- Freispruch heißt **nicht**, dass die Unschuld bewiesen ist, sondern nur: Die Beweise reichen nicht.

---

## 2. Die Begriffe

| Begriff | Bedeutung |
|---|---|
| **Nullhypothese H₀** | die bisherige Annahme, der „Normalzustand“, z. B. p = 0,6 (oder p ≤ 0,6) |
| **Gegenhypothese H₁** | das, was man **zeigen** möchte, z. B. p > 0,6 |
| **Stichprobenumfang n** | wie viele Versuche man macht, z. B. 50 Patienten |
| **Testgröße X** | Anzahl der Treffer in der Stichprobe; unter H₀ **binomialverteilt** mit n und p₀ |
| **Signifikanzniveau α** | höchstens erlaubte Wahrscheinlichkeit, H₀ **zu Unrecht** abzulehnen, meist **5 %** |
| **Ablehnungsbereich K** | Ergebnisse, bei denen man H₀ verwirft (so unwahrscheinlich unter H₀) |
| **Annahmebereich** | alle übrigen Ergebnisse: H₀ wird **beibehalten** |
| **Entscheidungsregel** | „Wenn X ≥ … , dann wird H₀ abgelehnt.“ |

---

## 3. Drei Arten von Tests

| Test | H₁ | Ablehnungsbereich | Signalwörter |
|---|---|---|---|
| **rechtsseitig** | p > p₀ | **große** Werte von X | „besser“, „mehr“, „gestiegen“ |
| **linksseitig** | p < p₀ | **kleine** Werte von X | „schlechter“, „weniger“, „gesunken“ |
| **zweiseitig** | p ≠ p₀ | **beide** Ränder, je **α/2** | „verändert“, „anders“, „stimmt die Angabe?“ |

---

## 4. Ablauf an einem Beispiel (rechtsseitig)

**Situation:** Ein bisheriges Medikament wirkt bei **60 %** der Patienten. Ein Hersteller behauptet, sein neues Medikament wirke **besser**. Es wird an **n = 50** Patienten getestet, **α = 5 %**.

**Schritt 1 – Hypothesen**

- H₀: p = 0,6 (bzw. p ≤ 0,6): nicht besser
- H₁: p > 0,6: besser. **Das, was gezeigt werden soll, kommt in H₁.**

**Schritt 2 – Testgröße**
X = Anzahl der Patienten, bei denen es wirkt. Unter H₀ gilt: X ~ B(50; 0,6). Erwartungswert μ = 50 · 0,6 = 30.

**Schritt 3 – Ablehnungsbereich bestimmen**
Gesucht ist das **kleinste k** mit P(X ≥ k) ≤ 0,05.

| k | P(X ≥ k) bei p = 0,6 |
|---|---|
| 35 | 0,0955 |
| 36 | 0,0540 → noch zu groß |
| **37** | **0,0280** → erstmals ≤ 0,05 ✓ |

→ Ablehnungsbereich **K = {37; …; 50}**

**Schritt 4 – Entscheidungsregel**
„Wirkt das Medikament bei **mindestens 37** von 50 Patienten, wird H₀ abgelehnt. Man geht dann davon aus, dass es besser wirkt.“

**Schritt 5 – Fehler bewerten**

- Tatsächliche Irrtumswahrscheinlichkeit: **α = P(X ≥ 37) ≈ 2,8 %**. Wegen der ganzen Zahlen liegt sie unter den erlaubten 5 %.
- Wirkt das Medikament in Wahrheit bei 70 %, wird das mit Wahrscheinlichkeit **β = P(X ≤ 36 | p = 0,7) ≈ 67 %** übersehen. Bei 80 % sind es nur noch ≈ 11 %.

**Rechner:** P(X ≥ k) = 1 − P(X ≤ k − 1) = 1 − binomcdf(n, p, k − 1).

---

## 5. Fehler 1. und 2. Art

| | H₀ ist **wahr** | H₀ ist **falsch** |
|---|---|---|
| H₀ wird **abgelehnt** | **Fehler 1. Art** (falscher Alarm) – Wahrscheinlichkeit höchstens α | richtig ✓ |
| H₀ wird **beibehalten** | richtig ✓ | **Fehler 2. Art** (Veränderung übersehen) – Wahrscheinlichkeit β |

- **Gericht:** Fehler 1. Art = einen Unschuldigen verurteilen. Fehler 2. Art = einen Schuldigen freisprechen.
- **Beispiel:** Fehler 1. Art = man glaubt dem Hersteller, obwohl das Medikament nicht besser ist. Fehler 2. Art = das bessere Medikament wird nicht erkannt.
- β kann man nur ausrechnen, wenn man ein **konkretes wahres p** annimmt.

---

## 6. Das bringt dir Vorteile im Unterricht

1. **„H₀ wird nie bewiesen.“** Beibehalten heißt nur: Die Daten reichen nicht, um H₀ abzulehnen.
2. **Was man zeigen will, gehört in H₁.** Nur die Ablehnung von H₀ ist aussagekräftig, weil man ihren Fehler (α) kontrolliert.
3. **α und β hängen zusammen.** Macht man α kleiner, wird der Ablehnungsbereich kleiner und β größer. **Beide** Fehler werden nur kleiner, wenn man **n vergrößert**.
4. **Wer formuliert H₀?** Das hängt von der **Interessenlage** ab: Ein Hersteller will seine Behauptung bestätigen, ein Verbraucherschutz will Betrug erkennen. Das ist eine typische Abi-Frage („Begründen Sie die Wahl der Nullhypothese aus Sicht von …“).
5. **Signifikant heißt nicht wichtig.** Ein Ergebnis kann statistisch signifikant, aber praktisch bedeutungslos sein.
6. **Näherung mit der Normalverteilung:** Ist σ = √(n·p·(1−p)) > 3 (Laplace-Bedingung), liegt die Grenze rechtsseitig bei etwa μ + 1,64σ. Im Beispiel: 30 + 1,64 · 3,46 ≈ 35,7. Das passt grob zu k = 37, die exakte Rechnung mit der Binomialverteilung ist genauer.

**Fragen, die du im Unterricht stellen kannst:**

- „Warum nimmt man meistens 5 % und nicht 1 %?“ (Kompromiss zwischen Fehler 1. und 2. Art)
- „Kann man aus einem Test sicher wissen, dass H₀ falsch ist?“ (Nein, nur mit Irrtumswahrscheinlichkeit α)

---

## 7. Typische Fehler

- Behauptung und Gegenteil **vertauscht** (was gezeigt werden soll, gehört in **H₁**)
- P(X ≥ k) mit P(X ≤ k) verwechselt → **1 − P(X ≤ k − 1)**
- Das k gewählt, bei dem P(X ≥ k) **knapp über** α liegt (hier 36 statt 37)
- „H₀ ist bewiesen“ statt „H₀ kann nicht abgelehnt werden“
- Bei zweiseitigen Tests nicht **α/2** pro Seite
- Fehler 1. und 2. Art verwechselt

---

## Kurzversion

- **Hypothesentest:** Mit einer Stichprobe prüfen, ob eine Behauptung über p abgelehnt werden muss.
- **H₀** = bisheriger Zustand, **H₁** = was man zeigen will. **α** (meist 5 %) = erlaubte Wahrscheinlichkeit für einen Fehlalarm.
- **Ablauf:** Hypothesen → X ~ B(n; p₀) → kleinstes k mit P(X ≥ k) ≤ α → Entscheidungsregel → Fehler bewerten.
- **Beispiel:** n = 50, p₀ = 0,6, α = 5 % → K = {37; …; 50}, tatsächliches α ≈ 2,8 %.
- **Fehler 1. Art:** H₀ wahr, aber abgelehnt (höchstens α). **Fehler 2. Art:** H₀ falsch, aber beibehalten (β).
- **Merksatz:** H₀ wird nie bewiesen. Größeres n verkleinert beide Fehler.
