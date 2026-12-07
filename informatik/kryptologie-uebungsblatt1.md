# Informatik – Kryptologie, Übungsblatt 1

Sicherheitsziele, Grundbegriffe und Cäsarchiffre (MSS 13 Inf_3), gelöst am 07.12.2026. Handschrift-Fassung: `handschrift/texte/text_info_kryptologie_ub1.py`. Alle Chiffren sind per Skript nachgeprüft.

## Aufgabe 1 – Phishing-Mail
**a) Merkmale:**
- Linktext `amazon.de/verifizierung`, echtes Ziel `amazon-kundencenter.de`
- Zeitdruck und Drohung (Löschung nach 48 Stunden)
- Passwortabfrage über einen Link
- Zusätzlich: Sprachfehler („Zugriff auch Ihren“), nur http.

**b) Mailprogramm:**
- Hauptmerkmal: Es vergleicht den angezeigten Linktext mit dem echten Linkziel.
- Außerdem prüft es den Absender-Server (die Absenderadresse ist leicht zu fälschen) und gleicht mit Listen bekannter Betrugsseiten und typischen Wörtern ab.

**c) Folgen der Dateneingabe:**
- Die Daten landen bei den Betrügern.
- Diese können sich einloggen, das Passwort ändern und mit gespeicherten Zahlungsdaten bestellen.
- Sie probieren das Passwort auch bei anderen Diensten aus.

## Aufgabe 2 – Sicherheitsziele
| | Antwort |
|---|---|
| a) | **Authentizität** (gibt sich als Amazon aus) und **Vertraulichkeit** (Passwort an Unbefugte). Als Folge auch **Verbindlichkeit**: Bestellungen im Namen des Opfers. Die **Integrität** ist nicht direkt verletzt. |
| b) (i) löschen | „Gib Eve **nicht** den Schlüssel“ → Eve löscht „nicht“ |
| b) (ii) ändern | Eve ersetzt in einem Überweisungsauftrag die Kontonummer durch ihre eigene |
| b) verletzt | **Integrität** |
| c) | Vertraulichkeit: Briefumschlag/Tresor · Integrität: Siegel/Plombe · Authentizität: Unterschrift/Stempel/Ausweis · Verbindlichkeit: Unterschrift vor Zeugen/Notar, Einschreiben mit Rückschein |

## Aufgabe 3 – Fachbegriffe
- **Kryptologie** = Oberbegriff = **Kryptografie** (Ver- und Entschlüsseln) + **Kryptoanalyse** (Brechen ohne Schlüssel). Die beiden Teilgebiete sind Gegenspieler und treiben sich gegenseitig an.
- **Klartext** = lesbare Nachricht · **Geheimtext** = verschlüsselte Nachricht · **Schlüssel** = vereinbarte Information oder Rechenvorschrift

## Aufgabe 4 – Kommunikationsmodell
**a) Rollen:**
- Der Sender verschlüsselt mit D: `HEUTE ABEND AM BRUNNEN` → `KHXWH DEHQG DP EUXQQHQ`.
- Der Empfänger entschlüsselt mit D.
- Der Angreifer fängt den Geheimtext ab, ohne den Schlüssel zu kennen.

**b) Ziele des Angreifers:** mitlesen (Vertraulichkeit) und verfälschen (Integrität).

**c) Warum der Schlüssel geheim bleiben muss:**
- Wer den Schlüssel kennt, kann alles lesen.
- Er kann außerdem gefälschte Nachrichten verschlüsseln, die als echt gelten.
- Das Verfahren selbst ist meist bekannt, deshalb ist der Schlüssel das einzige Geheimnis.

## Aufgabe 5 – Cäsarchiffre
- **a)** Schlüssel K = Verschiebung um 10:

| Klartext | `ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
|---|---|
| Geheimtext | `KLMNOPQRSTUVWXYZABCDEFGHIJ` |

- **b)** `KRYPTOLOGIE` → **`UBIZDYVYQSO`**
- **c)** `FGNYZW NR RFJWE` mit F (5 zurück) → **`ABITUR IM MAERZ`**

## Aufgabe 6 – Kryptoanalyse
- **a)** **INFORMATIK MACHT SPASS**, Schlüssel **H** (Verschiebung 7)
- **b)** Vorgehen: Brute Force, also alle Verschiebungen ausprobieren, am besten erst nur am ersten Wort.
  - Im ungünstigsten Fall sind **25 Versuche** nötig.
  - Eine Häufigkeitsanalyse scheitert hier am zu kurzen Text: H und Z kommen je 3-mal vor, aber H steht nicht für E.
- **c)** Teilgebiet: **Kryptoanalyse**

## Aufgabe 7 – Symmetrie
- **Warum symmetrisch:** Zum Ver- und Entschlüsseln wird derselbe Schlüssel benutzt (vorwärts bzw. rückwärts verschieben).
- **Größte Schwäche:** Es gibt nur 25 sinnvolle Schlüssel, alle lassen sich schnell durchprobieren.
- **Zusätzliche Schwäche:** Die Buchstabenhäufigkeit bleibt erhalten.

## Warum so / was bringt Punkte / typische Fehler
- **Operatoren beachten:**
  - „Nenne“ = Stichpunkt reicht.
  - „Begründe/Erkläre“ = Ursache und Folge.
- **Bei 5b/c Zwischenschritt zeigen** (Zuordnung), nicht nur das Ergebnis.
- **Typische Fehler:**
  - Beim Entschlüsseln in die falsche Richtung schieben.
  - Am Ende des Alphabets nicht wieder bei A anfangen.
  - Integrität und Authentizität verwechseln:
    - Integrität = Inhalt unverändert.
    - Authentizität = Absender echt.

## Kurzversion
- **Vier Ziele:** Vertraulichkeit (nur Empfänger liest), Integrität (unverändert), Authentizität (echter Absender), Verbindlichkeit (nicht abstreitbar).
- **Kryptologie** = Kryptografie (verschlüsseln) + Kryptoanalyse (brechen).
- **Cäsar:** jeden Buchstaben um den Schlüssel verschieben, symmetrisch, nur 25 Schlüssel → Brute Force.
