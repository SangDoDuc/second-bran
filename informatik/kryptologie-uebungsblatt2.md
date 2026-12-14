# Informatik – Kryptologie, Übungsblatt 2

Ersetzung, Häufigkeitsanalyse, Vigenère und One-Time-Pad (MSS 13 Inf_3), gelöst am 14.12.2026.

- Handschrift-Fassung: `handschrift/texte/text_info_kryptologie_ub2.py`
- Alle Chiffren und Programme wurden mit Python ausgeführt und geprüft.

## Aufgabe 1
| | Lösung |
|---|---|
| a | `WICHTEL` mit D → **ZLFKWHO** |
| b | **25** sinnvolle Schlüssel (A verschiebt nicht) |
| c | 25 · 30 s = **750 s = 12,5 min** |

## Aufgabe 2
**a)** `chiffrieren("XYZ!", "D")` → **`ABC!`**
- **Zeile 3:** Die Verschiebung ist die Position des Schlüsselbuchstabens (D = 3).
- **`% 26`:** Nach Z geht es wieder bei A los, z. B. (23 + 3) % 26 = 0 = A.
- **Zeile 9/10:** Zeichen, die keine Buchstaben sind, werden unverändert übernommen.

**b)** Die Funktion bleibt gleich bis auf eine Zeile:

```python
def dechiffrieren(geheimtext, schluessel):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    verschiebung = alphabet.index(schluessel)
    klartext = ""
    for zeichen in geheimtext:
        if zeichen in alphabet:
            position = alphabet.index(zeichen)
            klartext = klartext + alphabet[(position - verschiebung) % 26]   # minus statt plus
        else:
            klartext = klartext + zeichen
    return klartext
```

**c)** Die Rätselkette:

| Aufruf | Klartext | nächster Schlüssel |
|---|---|---|
| `dechiffrieren(n1, "D")` | FROHE WEIHNACHTEN! DER NAECHSTE SCHLUESSEL IST DER ANFANGSBUCHSTABE DES RENTIERS MIT DER ROTEN NASE. | R (Rudolph) |
| `dechiffrieren(n2, "R")` | SEHR GUT! DER NAECHSTE SCHLUESSEL IST DER ANFANGSBUCHSTABE DES BAUMS AUS DEM LIED O ...BAUM. | T (Tannenbaum) |
| `dechiffrieren(n3, "T")` | GESCHAFFT! IHR HABT DIE RAETSELKETTE GELOEST. FROHE FERIEN UND EINEN GUTEN RUTSCH! | – |

**d)** Das Programm probiert alle Schlüssel durch:

```python
def knacken(geheimtext):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for buchstabe in alphabet:
        print(buchstabe, dechiffrieren(geheimtext, buchstabe))
```

- Schlüssel: **K**
- Klartext: **UNTER DEM WEIHNACHTSBAUM LIEGT EIN NEUER LAPTOP. LEIDER OHNE PASSWORT.**
- Teilgebiet: **Kryptoanalyse** (Brute Force)

**e)** Beispiel: Aus „FROHE WEIHNACHTEN UND SCHOENE FERIEN!“ wird mit Schlüssel M → `RDATQ IQUTZMOTFQZ GZP EOTAQZQ RQDUQZ!`

## Aufgabe 3
**a)** `DIESPINNENDIEROEMER` → **CASJYAMMSMCASNTSBSN**

**b)** `HGCGJJVABBV` → **JA DAS STIMMT**

**c)** Anzahl der Zuordnungstabellen:
- 26! = 403 291 461 126 605 635 584 000 000, also rund **4 · 10²⁶**
- Zum Vergleich: Die Cäsarchiffre hat nur 25 Schlüssel.
- Brute Force ist praktisch unmöglich: Bei 10⁹ Versuchen pro Sekunde dauert es rund 1,3 · 10¹⁰ Jahre.

**d)** Die beiden Lücken:
- Zeile 5: `alphabet.index(zeichen)`
- Zeile 6: `geheimalphabet[position]`

**e)** Die Rollen der beiden Alphabete werden vertauscht:

```python
def zuruecksetzen(geheimtext, geheimalphabet):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    klartext = ""
    for zeichen in geheimtext:
        position = geheimalphabet.index(zeichen)
        klartext = klartext + alphabet[position]
    return klartext
```

## Aufgabe 4
**a)** Zuordnung über die Häufigkeit:
- **Y = E**: Y ist mit ca. 17 % am häufigsten, E im Deutschen auch (17,4 %).
- **U = N**: U ist mit ca. 10 % am zweithäufigsten, N auch (9,8 %).

**b)** Reihenfolge der gefundenen Zuordnungen:
1. H = E (18 %)
2. Q = N (12 %)
3. IZH = DIE → I = D, Z = I
4. IHL = DER → L = R
5. CQI = UND → C = U
6. DWT = SCH → D = S, W = C, T = H
7. ZDR = IST → R = T
8. Der Rest folgt aus den Wörtern: B = V, A = O, X = L, O = G, J = A, Y = F, P = M, N = K, U = W, E = Y, G = P, F = B, K = Z

**Klartext:** DIE KRYPTOLOGIE IST DIE WISSENSCHAFT VON DER VERSCHLUESSELUNG UND ENTSCHLUESSELUNG VON INFORMATIONEN. SCHON IN DER ANTIKE WURDEN GEHEIME NACHRICHTEN VERSCHICKT, DENN HERRSCHER UND HEERFUEHRER WOLLTEN NICHT, DASS IHRE BOTEN ODER DIE FEINDE DIE NACHRICHTEN LESEN KONNTEN. HEUTE SCHUETZT DIE VERSCHLUESSELUNG UNSERE DATEN IM INTERNET.

**c)** Warum die Häufigkeitsanalyse funktioniert:
- Jeder Klartextbuchstabe wird immer zum selben Geheimtextbuchstaben (monoalphabetisch).
- Die Häufigkeiten bleiben also erhalten, nur die Buchstaben heißen anders.
- Man löst Buchstabe für Buchstabe, statt alle Schlüssel durchzuprobieren.

**d)**
- **(i)**
  - `anzahl` ist eine Liste mit 26 Zählern: Index 0 steht für A, Index 1 für B usw.
  - Zeile 5 sorgt dafür, dass nur Buchstaben gezählt werden.
  - Zeile 6 erhöht den passenden Zähler um 1.
  - Für BANANE gilt: **anzahl[0] = 2, anzahl[1] = 1, anzahl[13] = 2**.
- **(ii)** Ausgabe der Anteile in Prozent:

```python
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
anzahl = zaehlen(text)
gesamt = sum(anzahl)
for i in range(26):
    if anzahl[i] != 0:
        print(alphabet[i], round(anzahl[i] / gesamt * 100, 1), "%")
```

## Aufgabe 5
**a)** Verschlüsseln mit dem Quadrat:
- Zeile H und Spalte G schneiden sich bei **N** (entspricht Cäsar mit H, also 7 weiter).
- Dechiffrieren: In Zeile H das N suchen und oben die Spalte ablesen → G.

**b)** `HALLOWIEGEHTS` mit ESEL → **LSPWSOMPKWLEW**

**c)** `LMSXEGXTXUS` mit ZEBRA → **MIR GEHTS GUT**

**d)** Folge für die Häufigkeitsanalyse:
- Gleiche Klartextbuchstaben werden zu verschiedenen Geheimtextbuchstaben.
- Dadurch verwischen die Häufigkeiten, und die einfache Analyse scheitert.
- Kennt man aber die Schlüssellänge, ist jede Spalte wieder eine Cäsarchiffre.

**e)**
- **(i)** `i % len(schluessel)` läuft mit dem Schlüssel ESEL so: 0, 1, 2, 3, 0, 1, 2. Das ergibt die Schlüsselbuchstaben E, S, E, L, E, S, E.
- **(ii)** In Zeile 7 muss `(k - s) % 26` stehen.
- **(iii)** Bei einem Schlüssel aus genau einem Buchstaben, z. B. `"D"`:
  - `i % 1` ist immer 0, also bleibt die Verschiebung immer gleich.
  - Das ist genau die Cäsarchiffre.

## Aufgabe 6
**a)** Mit dem Geheimtext TSBAC ergeben sich diese Schlüssel:
- KATZE → **JSIBY**
- PFERD → **ENXJZ**
- TIGER → **AKVWL**

**b)** Bedeutung für Eve:
- Zu jedem Wort mit 5 Buchstaben gibt es einen passenden, gleich wahrscheinlichen Schlüssel.
- Eve kann deshalb nicht entscheiden, welches Wort gemeint ist.
- Das Verfahren ist beweisbar sicher.

**c)** Warum das One-Time-Pad trotzdem kaum genutzt wird:
- Der Schlüssel ist so lang wie die Nachricht.
- Er muss vorher sicher ausgetauscht werden.
- Er muss echt zufällig sein.
- Er darf nur einmal benutzt werden.
- Aufbewahren und Vernichten der Schlüssel ist aufwendig.

## Aufgabe 7
**a)**

| Verfahren | Funktionsweise | Anzahl Schlüssel | Angriff |
|---|---|---|---|
| Cäsar | alle Buchstaben um denselben Wert verschieben | 25 | Brute Force |
| Ersetzung | beliebige Zuordnungstabelle | 26! ≈ 4 · 10²⁶ | Häufigkeitsanalyse |
| Vigenère | Schlüsselwort, jeder Buchstabe mit eigenem Cäsar | 26^Länge | Schlüssellänge finden, dann Häufigkeitsanalyse pro Spalte |
| One-Time-Pad | Vigenère mit zufälligem Schlüssel in Textlänge, nur einmal | 26^Textlänge | keiner bei richtiger Nutzung |

**b)** Großer Schlüsselraum allein reicht nicht:
- Die Ersetzung hat viel mehr Schlüssel als Cäsar, ist aber trotzdem leicht zu knacken.
- Der Angreifer nutzt die Struktur der Sprache statt Brute Force.

**c)** Kerckhoffs-Prinzip:
- Verfahren lassen sich nicht dauerhaft geheim halten.
- Ein Schlüssel ist schnell getauscht, ein Verfahren nicht.
- Öffentliche Verfahren werden von vielen Experten geprüft.
- Geheimhaltung des Verfahrens („Security by Obscurity“) ist trügerisch.

## Warum so / was bringt Punkte / typische Fehler
- **Bei Code-Aufgaben:** Lauffähiger Code bringt die Punkte. Kleine Abweichungen bei Variablennamen sind egal, die Einrückung muss aber stimmen.
- **Bei 4b:** Die Reihenfolge der Zuordnungen ist ausdrücklich gefragt. Nur den Klartext hinzuschreiben reicht nicht.
- **Typische Fehler:**
  - Beim Dechiffrieren `+` statt `-` verwenden.
  - Glauben, das One-Time-Pad sei unsicher, weil Brute Force möglich ist. Brute Force liefert dort jeden Text, also keine Information.
  - Den Schlüsselraum mit der tatsächlichen Sicherheit gleichsetzen.

## Kurzversion
- **Cäsar:** 25 Schlüssel, knackbar per Brute Force.
- **Ersetzung:** 26! Schlüssel, knackbar per Häufigkeitsanalyse.
- **Vigenère:** verwischt die Häufigkeiten, knackbar über die Schlüssellänge.
- **One-Time-Pad:** perfekt sicher, aber unpraktisch.
- **Kerckhoffs:** Nur der Schlüssel ist geheim, das Verfahren ist öffentlich.
