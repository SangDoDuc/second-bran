---
pagetitle: Kondensator und Schwingkreis von null
---

# Physik LK – Kondensator & Schwingkreis von null erklärt

Begleitheft zum Übungsheft C des Lehrers (Teil 1 von 3), [Link zum Übungsheft](https://claude.ai/artifact/Pu5ZzFvKYw2Sh8f4j5yNC2).
Vorabi-Klausur: **Freitag, 11.12.2026**. Erstellt am 02.12.2026.
So nutzt du dieses Heft: Erst hier ein Kapitel lesen, dann die passenden Aufgaben im Übungsheft machen. Die Verweise wie **→ Heft 1 · 1.3** sagen dir, welche.

---

## 0. Lernplan bis Freitag

| Tag | Was (ca. 45–60 min) | Übungsheft |
|---|---|---|
| **Do 03.12** | Kap. 1–2: Ladung, Feld, Spannung, Kondensator, Kapazität | 1 · 1.1–1.4 |
| **Fr 04.12** | Kap. 3: angeschlossen oder getrennt, Dielektrikum | 1 · 2.1, Labor, 2.2 |
| **Sa 05.12** | Kap. 4: Schaltungen, teilweise gefüllter Kondensator | 1 · 2.3, 3.1, 3.2 |
| **So 06.12** | Kap. 5: Messreihen auswerten | 2 · 2.1–2.3 |
| **Mo 07.12** | Kap. 6–7: Spule, Ablauf im Schwingkreis, Energie, Thomson | 3 · 1.1–1.4, 2.1–2.2 |
| **Di 08.12** | Kap. 8–9: Differentialgleichung, Dämpfung, Anwendungen | 3 · 2.3–2.4, 3.1–3.2 |
| **Mi 09.12** | **Probeklausur** mit Timer (65 min), danach selbst bewerten | 4 |
| **Do 10.12** | Fehler aus der Probeklausur nacharbeiten, Kurzversion (Kap. 11) lesen, früh schlafen | – |

Ehrlich: Teil 1 ist nur ein Drittel der Klausur. Frag deinen Lehrer, was in Teil 2 und 3 drankommt, und plane dafür ebenfalls Zeit ein.

---

## 1. Ladung, Feld und Spannung – die Grundlagen

| Begriff | Was es ist | Einheit | Vergleich |
|---|---|---|---|
| **Ladung Q** | Menge an „Elektrizität“, positiv oder negativ. Gleiche Ladungen stoßen sich ab, ungleiche ziehen sich an | C (Coulomb) | Wassermenge |
| **elektrisches Feld E** | der Raum um Ladungen, in dem auf andere Ladungen eine Kraft wirkt: **E = F / q** | N/C = V/m | Gefälle eines Hangs |
| **Spannung U** | Energie, die eine Ladung zwischen zwei Punkten gewinnt oder verliert, pro Ladung | V (Volt) | Höhenunterschied |

**Feldlinien – die Regeln (→ Heft 1 · 1.1)**

1. Sie beginnen an **+** und enden an **−**.
2. Sie zeigen in die Richtung der Kraft auf eine **positive** Probeladung.
3. Sie stehen **senkrecht** auf Leiteroberflächen.
4. Sie **schneiden sich nie**.
5. Je **dichter** sie liegen, desto **stärker** ist das Feld.

**Homogenes Feld** (zwischen zwei parallelen Platten): Die Feldlinien sind parallel, gleich gerichtet und gleich dicht, E ist also überall gleich groß. Am Rand der Platten biegen sie sich nach außen (**Randfeld**). Dort ist das Feld inhomogen, das wird meist vernachlässigt.

Im homogenen Feld gilt: **E = U / d** (d = Plattenabstand).

<svg viewBox="0 0 320 170" width="320" xmlns="http://www.w3.org/2000/svg" font-family="Arial" font-size="12"><rect x="60" y="20" width="200" height="9" fill="#b91c1c"/><rect x="60" y="141" width="200" height="9" fill="#1e3a8a"/><text x="270" y="30" font-size="16" font-weight="bold" fill="#b91c1c">+</text><text x="270" y="151" font-size="16" font-weight="bold" fill="#1e3a8a">−</text><g stroke="#2563eb" stroke-width="1.6"><line x1="85" y1="31" x2="85" y2="137"/><line x1="115" y1="31" x2="115" y2="137"/><line x1="145" y1="31" x2="145" y2="137"/><line x1="175" y1="31" x2="175" y2="137"/><line x1="205" y1="31" x2="205" y2="137"/><line x1="235" y1="31" x2="235" y2="137"/></g><g fill="#2563eb"><path d="M80,130 L90,130 L85,139Z"/><path d="M110,130 L120,130 L115,139Z"/><path d="M140,130 L150,130 L145,139Z"/><path d="M170,130 L180,130 L175,139Z"/><path d="M200,130 L210,130 L205,139Z"/><path d="M230,130 L240,130 L235,139Z"/></g><text x="10" y="90" fill="#333">d</text><line x1="25" y1="29" x2="25" y2="141" stroke="#333"/><text x="160" y="166" text-anchor="middle" fill="#333">homogenes Feld: E = U / d, Feldlinien von + nach −</text></svg>

---

## 2. Der Kondensator

**Was ist das?** Zwei leitende Platten, die sich nicht berühren. Legt man eine Spannung an, sammelt sich auf einer Platte +Q, auf der anderen −Q. Der Kondensator **speichert Ladung und Energie**.

**Kapazität C = Q / U** (→ Heft 1 · 1.2)

- Sie sagt, **wie viel Ladung pro Volt** der Kondensator aufnehmen kann.
- Einheit: **F (Farad)** = C/V. Typische Werte sind sehr klein: pF (10⁻¹²), nF (10⁻⁹), µF (10⁻⁶).
- **Vergleich:** Ein Wassertank. U ist die Füllhöhe, Q die Wassermenge, C die Grundfläche. Ein breiter Tank (großes C) fasst bei gleicher Höhe viel mehr Wasser.

**Plattenkondensator: C = ε₀ · εᵣ · A / d**

- **A** = Fläche einer Platte: größere Platten bedeuten mehr Platz für Ladung, C wird größer.
- **d** = Abstand: Je näher die Platten, desto stärker ziehen sich + und − an, C wird größer.
- **ε₀ = 8,854 · 10⁻¹² F/m** (elektrische Feldkonstante, steht in der Formelsammlung)
- **εᵣ** = Permittivitätszahl des Stoffes zwischen den Platten: Luft ≈ 1, Polystyrol ≈ 2,5, Glas ≈ 5–10, Wasser ≈ 80

**Energie im Kondensator: W = ½ · C · U² = ½ · Q · U = Q² / (2C)**

**Rechenbeispiel (→ Heft 1 · 1.3):** Platten 12 cm × 12 cm, d = 3,0 mm, U = 200 V

1. A = (0,12 m)² = 0,0144 m², d = 0,003 m. **Immer zuerst in m umrechnen!**
2. C = 8,854·10⁻¹² · 0,0144 / 0,003 ≈ 4,25·10⁻¹¹ F = **42,5 pF**
3. Q = C · U ≈ **8,5 nC** · E = U/d ≈ **6,7·10⁴ V/m** · W = ½CU² ≈ **8,5·10⁻⁷ J**

**Vorsätze (→ Heft 1 · 1.4):** p = 10⁻¹² · n = 10⁻⁹ · µ = 10⁻⁶ · m = 10⁻³ · k = 10³ · M = 10⁶. Im Taschenrechner die **EXP-/×10ˣ-Taste** verwenden.

---

## 3. Angeschlossen oder getrennt? Und was macht ein Dielektrikum?

### Die wichtigste Frage zuerst: Was bleibt konstant? (→ Heft 1 · 2.1)

- **An der Quelle angeschlossen:** Die Quelle hält **U konstant**. Ladung kann nachfließen oder abfließen.
- **Von der Quelle getrennt:** **Q bleibt konstant**, denn die Ladung kann nirgendwohin.

Dann rechnest du mit C = ε₀εᵣA/d, Q = C·U und E = U/d.

| Änderung | angeschlossen (U fest) | getrennt (Q fest) |
|---|---|---|
| **d verdoppeln** | C halb, Q halb, E halb | C halb, **U doppelt**, E bleibt |
| **Dielektrikum (εᵣ = 6) einschieben** | C ·6, **Q ·6**, E bleibt | C ·6, **U : 6**, **E : 6** |

### Dielektrikum im Teilchenmodell (→ Heft 1 · 2.2) – typische Begründungsaufgabe
Argumentationskette, Schritt für Schritt:

1. Das Feld wirkt auf die Moleküle im Isolator: Elektronenhüllen werden zur +Platte gezogen, Kerne zur −Platte. Es entstehen **Dipole** (**Verschiebungspolarisation**). Moleküle, die schon Dipole sind (z. B. Wasser), **drehen sich** in Feldrichtung (**Orientierungspolarisation**).
2. Im Inneren heben sich benachbarte Dipolenden auf. An den Oberflächen bleiben aber **Polarisationsladungen** übrig: negativ an der +Platte, positiv an der −Platte.
3. Diese erzeugen ein **Gegenfeld**. Das Feld im Dielektrikum wird schwächer: **E = E₀ / εᵣ**.
4. Bei gleicher Ladung ist die Spannung U = E · d kleiner, also ist **C = Q/U größer**.

**Wasser vs. Polystyrol:** Wasser besteht aus permanenten Dipolen. Die Orientierungspolarisation ist stark, deshalb ist εᵣ ≈ 80. Polystyrol ist unpolar, es gibt nur die schwache Verschiebungspolarisation, deshalb ist εᵣ ≈ 2,5.

---

## 4. Schaltungen und teilweise gefüllte Kondensatoren

| Schaltung | Regel | Warum |
|---|---|---|
| **parallel** | **C = C₁ + C₂** | gleiche Spannung, die Ladungen addieren sich, wie eine größere Plattenfläche |
| **Reihe** | **1/C = 1/C₁ + 1/C₂** | gleiche Ladung, die Spannungen addieren sich. C wird **kleiner** als die kleinste Einzelkapazität |

Beispiel (→ Heft 1 · 2.3): 47 pF und 100 pF → parallel **147 pF**, Reihe **≈ 32 pF**.

**Teilweise gefüllt: parallel oder Reihe? (→ Heft 1 · 3.1, 3.2)**

| Lage des Dielektrikums | Grenzfläche zu den Feldlinien | Schaltung |
|---|---|---|
| **nebeneinander** (seitlich eingeschoben, eingetaucht) | **parallel** | **Parallelschaltung** |
| **übereinander** (Schicht auf einer Platte) | **senkrecht** | **Reihenschaltung** |

**Seitlich um x eingeschobene Platte** (Länge ℓ, Breite b):

- Kunststoffteil: C₁ = ε₀·εᵣ·b·x/d · Luftteil: C₂ = ε₀·b·(ℓ − x)/d
- C = C₁ + C₂ = **ε₀·b·ℓ/d + ε₀·b·(εᵣ − 1)/d · x = C₀ + k · x**
- Das ist eine **Gerade mit Achsenabschnitt C₀** (Luftkondensator): **linear, aber nicht proportional**.
- Aus der Steigung folgt: εᵣ = 1 + k·d / (ε₀·b).
- Probe: Bei x = 0 kommt der Luftkondensator heraus, bei x = ℓ der ganz gefüllte (εᵣ-fach).

---

## 5. Messreihen auswerten (→ Heft 2)

| Werkzeug | Wofür | So geht's |
|---|---|---|
| **Differenzenmethode** | zeigen, dass ein Zusammenhang **linear** ist | Bei gleichen Schritten Δx wächst y immer um etwa gleich viel. Schwankungen mit der Messunsicherheit vergleichen |
| **Quotientenmethode** | zeigen, dass ein Zusammenhang **proportional** ist | y/x ≈ konstant, nur wenn die Gerade **durch den Ursprung** geht |
| **Steigungsdreieck** | Steigung bestimmen | **großes** Dreieck über die ganze Ausgleichsgerade, nicht zwei benachbarte Punkte |
| **Interpolieren** | Wert zwischen zwei Messpunkten | x = x₁ + (y − y₁)/(y₂ − y₁) · (x₂ − x₁) |

**Typische Aufgabe „Beurteilen“ (→ Heft 2 · 2.3):**

1. **Kriterien** nennen, z. B. ist die Änderung pro mm größer als die Messunsicherheit? Reicht der Messbereich?
2. **Zahlen ausrechnen** und mit den Kriterien vergleichen.
3. Vor- und Nachteile **abwägen**.
4. **Klares Urteil mit Bedingung**: „(I) ist besser geeignet, (II) nur, wenn …“

---

## 6. Die Spule und die Selbstinduktion

- Fließt Strom durch eine Spule, entsteht ein **Magnetfeld**. Darin steckt Energie: **W_mag = ½ · L · I²**.
- **Induktivität L** (Einheit **H, Henry**) beschreibt, wie „träge“ die Spule ist.
- **Selbstinduktion:** Ändert sich der Strom, ändert sich das Magnetfeld. Das induziert in der Spule eine Spannung, die der Änderung **entgegenwirkt** (**Lenz'sche Regel**): **U_ind = −L · İ** (İ = dI/dt, Änderungsrate).
- **Merke:** Die Spule verhindert **sprunghafte** Stromänderungen.
  - Steigt der Strom, bremst sie den Anstieg.
  - Fällt er, will sie ihn aufrechterhalten.
- **Vergleich:** Eine Spule ist wie eine **schwere Masse**. Man kann sie nicht sofort beschleunigen und nicht sofort stoppen.
- Häufiger Fehler (→ Heft 3 · 1.1): U_ind ist proportional zur **Änderungsrate** von I, **nicht** zu I selbst.

---

## 7. Der Schwingkreis: was in einer Periode passiert

**Aufbau:** Kondensator + Spule in einem geschlossenen Kreis (ideal: ohne Widerstand). Start: Der Kondensator ist geladen.

| Zeitpunkt | Ladung Q | Strom I | Energie steckt … | Was passiert |
|---|---|---|---|---|
| **t = 0** | +Q₀ (maximal) | 0 | ganz im **elektrischen Feld** | Der Kondensator beginnt sich zu entladen. Die Spule bremst den Stromanstieg |
| **t = T/4** | 0 | **maximal** | ganz im **Magnetfeld** | Der Kondensator ist leer, aber die Spule **hält den Strom aufrecht** |
| **t = T/2** | −Q₀ (umgekehrt gepolt) | 0 | ganz im elektrischen Feld | Der Kondensator ist umgekehrt geladen |
| **t = 3T/4** | 0 | maximal, Gegenrichtung | ganz im Magnetfeld | wie bei T/4, nur andersherum |
| **t = T** | +Q₀ | 0 | elektrisch | alles wieder wie am Anfang |

- Die Energie **pendelt** zwischen Kondensator und Spule hin und her. Ohne Widerstand geht nichts verloren.
- **Q und I sind um T/4 verschoben:** Ist Q maximal, ist I null und umgekehrt.
- **W_el ~ Q²** hängt nicht vom Vorzeichen ab. Deshalb schwingt die Energie mit **T/2**, also doppelt so schnell.

**Analogie Federpendel (→ Heft 3 · 1.4)**

| Federpendel | Schwingkreis |
|---|---|
| Auslenkung x | Ladung Q |
| Geschwindigkeit v | Stromstärke I |
| Masse m (Trägheit) | Induktivität L |
| Federkonstante D | 1/C |
| Spannenergie ½Dx² | ½CU² = Q²/(2C) |
| Bewegungsenergie ½mv² | ½LI² |
| T = 2π√(m/D) | **T = 2π√(LC)** |

**Thomson-Gleichung (→ Heft 3 · 2.1, 2.2)**

- **T = 2π · √(L · C)** und **f = 1/T = 1 / (2π√(LC))**
- **Umstellen:** erst quadrieren, dann auflösen: **C = 1/(4π²f²L)**, **L = 1/(4π²f²C)**
- Beispiel: L = 2,2 mH, C = 470 pF → T ≈ **6,4 µs**, f ≈ **157 kHz**
- Proportionalitäten ohne Rechner:
  - C ×4 → f halbiert (f ~ 1/√C)
  - Größeres C oder L → **niedrigere** Frequenz

**Energie (→ Heft 3 · 1.3):** W = ½CU₀² = ½LI₀². Daraus folgt I₀ = √(2W/L).

---

## 8. Die Differentialgleichung (→ Heft 3 · 3.1) – Klausurniveau

**Weg 1: Maschenregel**

1. Im Kreis ohne Quelle ist die Summe der Spannungen null: **U_C + U_L = 0**
2. Einsetzen: U_C = Q/C, U_L = L·İ, und weil I = Q̇ gilt İ = Q̈
3. → **L · Q̈ + Q/C = 0**

**Weg 2: Energieerhaltung**

1. W = Q²/(2C) + ½ L Q̇² ist konstant, also gilt dW/dt = 0
2. Ableiten (Kettenregel!): Q·Q̇/C + L·Q̇·Q̈ = Q̇ · (Q/C + L·Q̈) = 0
3. Da Q̇ nicht immer null ist: **L · Q̈ + Q/C = 0**

**Lösung zeigen**

1. Ansatz: Q = Q₀ · sin(ωt)
2. Ableiten: Q̇ = ωQ₀ cos(ωt), Q̈ = −ω² Q₀ sin(ωt) = −ω² Q
3. Einsetzen: −Lω²Q + Q/C = 0 → ω² = 1/(LC)
4. → **ω = 1/√(LC)** und **T = 2π/ω = 2π√(LC)**. Das ist genau die Thomson-Gleichung.

**Phasenverschiebung:** I = Q̇ = ωQ₀ cos(ωt) = ωQ₀ sin(ωt + π/2). π/2 entspricht einer **Viertelperiode T/4**.

---

## 9. Dämpfung und Anwendungen

**Mit Widerstand R (→ Labor in Heft 3):**

- Die Amplitude nimmt **exponentiell** ab (Hüllkurve e^(−δt), δ = R/(2L)).
- Die Energie wird im Widerstand in **Wärme** umgewandelt.
- Die Periodendauer wird minimal größer. Bei kleiner Dämpfung ist das kaum messbar.

**Anwendungen (kommen gern in Klausuren vor):**

- **Radio-Abstimmkreis mit Drehkondensator** (→ Probeklausur): Drehen ändert die überlappende Fläche, damit C und damit f. Empfangen wird der Sender, dessen Frequenz gleich der Eigenfrequenz ist. Formel: C(α) = ε₀·εᵣ·r²·α/(2d), α im Bogenmaß.
- **Kapazitiver Sensor** (→ Heft 3 · 3.2): Feuchte erhöht εᵣ, damit wird C größer und f kleiner. Aus f lässt sich die Feuchte zurückrechnen.
- **Messgerät verfälscht die Messung** (→ Heft 3 · 2.3): Ein Tastkopf liegt parallel und erhöht C, dadurch sinkt f.

---

## 10. Begründen: Musterformulierungen (dein wichtigster Hebel)

| Frage | Musterantwort |
|---|---|
| Warum steigt C mit einem Dielektrikum? | Die Moleküle werden polarisiert. Polarisationsladungen an den Oberflächen erzeugen ein Gegenfeld, das Feld im Inneren wird schwächer. Bei gleicher Ladung ist U kleiner, also ist C = Q/U größer. |
| Warum bleibt E gleich, wenn man beim getrennten Kondensator d vergrößert? | Q bleibt konstant (die Ladung kann nicht abfließen). E = U/d = Q/(ε₀εᵣA) hängt nicht von d ab. |
| Warum fließt der Strom weiter, wenn der Kondensator leer ist? | Die Selbstinduktion der Spule wirkt der Abnahme des Stroms entgegen. Die Energie aus dem Magnetfeld hält den Strom aufrecht und lädt den Kondensator umgekehrt auf. |
| Warum ist der Strom am Anfang nicht sofort maximal? | Die Selbstinduktion bremst jede Stromänderung, die Stromstärke steigt nur allmählich an. |
| Warum schwingt die Energie mit T/2? | W_el ~ Q² ist unabhängig vom Vorzeichen. Der Kondensator ist pro Periode zweimal maximal geladen. |
| Warum ist die Anordnung eine Parallelschaltung? | Beide Bereiche liegen zwischen denselben Platten, also an derselben Spannung. Die Grenzfläche verläuft parallel zu den Feldlinien, die Ladungen addieren sich. |
| Warum ist C linear, aber nicht proportional zu x? | C(x) = C₀ + k·x hat einen Achsenabschnitt C₀ ≠ 0 (Luftkondensator bei x = 0). |

---

## 11. Kurzversion zum Abschreiben

- **E = U/d**, Feldlinien von **+ nach −**, homogen zwischen den Platten
- **C = Q/U**, **C = ε₀εᵣA/d**, **W = ½CU²**
- **angeschlossen: U fest · getrennt: Q fest**
- Dielektrikum: Polarisation → Gegenfeld → E kleiner → U kleiner → **C größer** (Wasser 80: Orientierungspolarisation)
- **parallel: C₁ + C₂ · Reihe: 1/C = 1/C₁ + 1/C₂** · nebeneinander = parallel, übereinander = Reihe
- Messreihe: Differenzen konstant = **linear**, Quotient konstant = **proportional**, großes Steigungsdreieck
- Spule: **U_ind = −L·İ**, **W = ½LI²**, bremst Stromänderungen (Lenz)
- Schwingkreis: Energie pendelt, Q und I um **T/4** verschoben, Energie mit **T/2**
- **T = 2π√(LC)**, **f = 1/(2π√(LC))**, **C = 1/(4π²f²L)**
- DGL: **L·Q̈ + Q/C = 0** (Maschenregel oder Energie), Lösung Q₀ sin(ωt), **ω = 1/√(LC)**
- Dämpfung: Amplitude exponentiell kleiner, Energie wird zu Wärme

## Typische Fehler

- cm, mm, pF nicht in **m und F** umgerechnet
- **angeschlossen und getrennt** verwechselt
- „Wenn der Kondensator leer ist, hört der Strom auf“ (falsch: genau dann ist er maximal)
- U_ind proportional zu I statt zu **İ**
- Bei der Thomson-Gleichung das **Quadrieren** vergessen
- Steigung aus zwei benachbarten Messpunkten statt aus einem großen Dreieck
- „proportional“ gesagt, obwohl die Gerade nicht durch den Ursprung geht
- Feldlinien von − nach + gezeichnet
