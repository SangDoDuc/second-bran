---
pagetitle: Informatik Klausur Rechnernetze – Lernplan und Probeklausur
---

# Informatik GK – Klausur Rechnernetze 30.11.2026: Lernplan + Probeklausur

Grundlage: die Zusammenfassung des Lehrers „Kommunikation in Rechnernetzen“ (3 Seiten, AB 1–6 + Z1).
Dieses Blatt **ersetzt sie nicht**. Es sagt dir, **wie** du sie lernst, und gibt dir eine **Probeklausur mit Lösungen am Ende**.

---

## 1. Lernplan (ca. 75 Minuten)

| Schritt | Was | Zeit |
|---|---|---|
| 1 | Zusammenfassung **Seite 1** lesen: Schichten + Adressen. Die Merke-Kästen **laut** lesen. | 15 min |
| 2 | **Seite 2**: Geräte, Weiterleitungstabelle, TCP/UDP, Handshake, Ports | 15 min |
| 3 | **Seite 3**: Topologien + die 5 Prüfungen bei Fehlern | 10 min |
| 4 | **Probeklausur** unten **ohne Spicken** rechnen | 25 min |
| 5 | Mit den Lösungen vergleichen, Fehler im Lehrerblatt nachlesen | 10 min |
| morgens | nur **Abschnitt 2 (Die 12 Dinge)** und Abschnitt 7 des Lehrerblatts („Prüfe dich selbst“) | 10 min |

Ehrlich: Die meisten Punkte gibt es bei **IP-Adressen/Netzmaske** und bei der **Weiterleitungstabelle**. Die musst du **rechnen können**, nicht nur gelesen haben. Deshalb ist Schritt 4 der wichtigste.

---

## 2. Die 12 Dinge, die sitzen müssen

1. **OSI-Schichten von oben nach unten** – Eselsbrücke: „**A**lle **d**eutschen **S**tudenten **t**rinken **v**erschiedene **S**orten **B**ier“ = **A**nwendung, **D**arstellung, **S**itzung, **T**ransport, **V**ermittlung, **S**icherung, **B**itübertragung (7 → 1).
2. **TCP/IP-Modell (4):** Anwendung · Transport · Internet · Netzzugang.
3. **Gerät → Schicht:** Kabel/Netzwerkkarte 1 · **Switch 2 (MAC)** · **Router 3 (IP)** · Webserver 7.
4. **Kapselung:** Jede Schicht packt beim Senden einen eigenen Header um das Paket, der Empfänger packt in umgekehrter Reihenfolge aus.
5. **IPv4:** 4 Blöcke × 8 Bit = 32 Bit, je 0–255. **Maske 255 = Netzanteil, 0 = Hostanteil.**
6. **/24 = 255.255.255.0** → **2⁸ − 2 = 254 Rechner**. Abzug: **Netzadresse** (…​.0) und **Broadcast** (…​.255). /16 = 255.255.0.0, /8 = 255.0.0.0.
7. **Gleicher Netzanteil → direkt. Anderer Netzanteil → ans Gateway** (= Router-Adresse **im eigenen Netz**).
8. **Weiterleitungstabelle:** Ziel = **Netzadresse des Zielnetzes** + Maske, nächstes Gateway = Nachbarrouter, Schnittstelle = eigene Karte. **Standardroute 0.0.0.0/0.0.0.0** = „alles Übrige“. **Rückweg nicht vergessen!**
9. **TCP** = verbindungsorientiert, zuverlässig, langsamer (Web, E-Mail, Dateien). **UDP** = verbindungslos, schnell, unzuverlässig (Video, Sprache, Spiele).
10. **Handshake:** SYN (seq = x) → SYN-ACK (seq = y, ack = x + 1) → ACK (ack = y + 1).
11. **Ports:** 80 HTTP · 443 HTTPS · 53 DNS · 25 SMTP · 21 FTP. IP → Rechner, Port → Programm.
12. **Dienste:** DNS = Name → IP · DHCP = verteilt Adressen · ARP = IP → MAC · ICMP = ping, Fehlermeldungen · 127.0.0.1 = Loopback · 192.168.x.x / 10.x.x.x / 172.16–31.x.x = privat · 169.254.x.x = Notadresse.

**Topologien:** Bus · Ring · **Stern (Standard im LAN)** · Baum (Schulnetz) · **Masche (Internet)**, jeweils mit 1 Vorteil und 1 Nachteil.

---

## 3. Probeklausur (ohne Lösungen rechnen!)

### Aufgabe 1 – Schichten (6 P.)

- **a)** Ordne zu, auf welcher **OSI-Schicht** (Nummer und Name) gearbeitet wird: HTTP · TCP · IP · Ethernet · Switch · Router.
- **b)** Erkläre in zwei Sätzen, was **Kapselung** bedeutet.

### Aufgabe 2 – Adressen (12 P.)
Ein Rechner hat die Adresse **172.16.5.130/24**.

- **a)** Gib die Netzmaske in Dezimalschreibweise an.
- **b)** Bestimme **Netzadresse** und **Broadcastadresse**.
- **c)** Wie viele Rechner können in diesem Netz adressiert werden? Begründe.
- **d)** Welche der folgenden Rechner liegen im **selben Netz** wie 172.16.5.130/24? Begründe: 172.16.5.7 · 172.16.6.130 · 172.16.5.255 · 172.16.5.254
- **e)** Wie viele Rechner passen in ein Netz mit der Maske **255.255.0.0**?
- **f)** Kürze die IPv6-Adresse **2001:0db8:0000:0000:0000:ff00:0042:8329**.

### Aufgabe 3 – Zwei Netze, zwei Router (14 P.)

**Aufbau:** PC-A ── Switch ── R1 ──── R2 ── Switch ── PC-B

| Netz A 192.168.1.0/24 | Router R1 | Verbindungsnetz 10.0.0.0/24 | Router R2 | Netz B 192.168.2.0/24 |
|---|---|---|---|---|
| PC-A: 192.168.1.10 | Seite A: 192.168.1.1 · Seite Mitte: 10.0.0.1 | | Seite Mitte: 10.0.0.2 · Seite B: 192.168.2.1 | PC-B: 192.168.2.20 |

- **a)** Welches **Gateway** trägst du bei PC-A ein, welches bei PC-B? Begründe.
- **b)** Ergänze für **R1** die Zeile, damit Pakete **Netz B** erreichen (Ziel · Netzmaske · Nächstes Gateway · Über Schnittstelle).
- **c)** Ergänze die passende Zeile für **R2** in Richtung **Netz A**.
- **d)** Ein Ping von PC-A an PC-B meldet **timeout**. R1 ist korrekt eingerichtet, bei R2 fehlt die Zeile aus c). Erkläre genau, wo das Paket hängen bleibt.
- **e)** Ein Schüler trägt bei R1 als Ziel **10.0.0.2** ein. Was ist falsch?

### Aufgabe 4 – Protokolle (10 P.)

- **a)** Ein Client startet den Handshake mit **seq = 100**, der Server wählt **seq = 300**. Gib alle drei Nachrichten mit seq/ack an.
- **b)** TCP oder UDP? Begründe jeweils: Videotelefonie · Online-Banking · Download einer PDF · Online-Spiel.
- **c)** Ein Browser ruft **https://www.gym-talfeld.de** auf. Nenne in der richtigen Reihenfolge, welche Dienste/Protokolle beteiligt sind (mindestens 3) und welchen Port der Server nutzt.

### Aufgabe 5 – Topologien (6 P.)

- **a)** In einem Computerraum hängen alle Rechner an einem Switch. Welche Topologie ist das? Nenne einen Vor- und einen Nachteil.
- **b)** Warum ist das Internet als **Masche** aufgebaut?

### Aufgabe 6 – Kurzfragen (8 P.)

- **a)** Warum beweist ein erfolgreicher Ping an **127.0.0.1** nichts über das Netz?
- **b)** Ein Rechner hat die Adresse **169.254.12.7**. Was ist wahrscheinlich passiert?
- **c)** Was macht **ARP**, und warum stehen in Filius vor dem ersten Ping immer zwei ARP-Zeilen?
- **d)** Was ist der Unterschied zwischen **Switch** und **Router**? (2 Unterschiede)

**Gesamt: 56 Punkte**

<div style="page-break-before:always"></div>

## 4. Lösungen

### Aufgabe 1

- **a)** HTTP → **7 Anwendung** · TCP → **4 Transport** · IP → **3 Vermittlung** · Ethernet → **2 Sicherung** (und 1) · Switch → **2 Sicherung** (liest MAC-Adressen) · Router → **3 Vermittlung** (liest IP-Adressen).
- **b)** Beim Senden fügt jede Schicht den Daten ihren eigenen **Kopf (Header)** hinzu, das Paket wird also immer weiter „eingepackt“. Beim Empfänger packt jede Schicht ihren Header in umgekehrter Reihenfolge wieder aus.

### Aufgabe 2

- **a)** /24 → **255.255.255.0**
- **b)** Netzadresse **172.16.5.0** (Hostanteil alle 0), Broadcast **172.16.5.255** (Hostanteil alle 1)
- **c)** 8 Hostbits → 2⁸ − 2 = **254**. Netzadresse und Broadcastadresse dürfen nicht an Rechner vergeben werden.
- **d)** Gleicher Netzanteil 172.16.5:
- **172.16.5.7** → ja, gleiches Netz
- 172.16.6.130 → **nein**, der Netzanteil ist anders (6 statt 5)
- 172.16.5.255 → im Netz, aber **Broadcastadresse**, also kein Rechner
- **172.16.5.254** → ja, gleiches Netz (letzte nutzbare Adresse)
- **e)** 16 Hostbits → 2¹⁶ − 2 = **65 534**
- **f)** Führende Nullen weg, die Nullblöcke durch :: ersetzen → **2001:db8::ff00:42:8329**

### Aufgabe 3

- **a)** PC-A: **192.168.1.1**, PC-B: **192.168.2.1**. Das Gateway ist immer die Adresse des Routers **im eigenen Netz**. Nur diese kann der PC direkt erreichen.
- **b)** R1: Ziel **192.168.2.0** · Maske **255.255.255.0** · Nächstes Gateway **10.0.0.2** · Schnittstelle **10.0.0.1**
- **c)** R2: Ziel **192.168.1.0** · Maske **255.255.255.0** · Nächstes Gateway **10.0.0.1** · Schnittstelle **10.0.0.2**
- **d)** Die **Hinfrage** kommt an: PC-A → R1 → R2 → PC-B. PC-B antwortet an sein Gateway R2. R2 hat aber **keine Zeile für Netz A** und weiß nicht, wohin mit der Antwort. Die **Rückantwort** bleibt bei R2 hängen, PC-A bekommt keine Antwort → **timeout**. (Merke: timeout unterscheidet nicht zwischen Hin- und Rückweg.)
- **e)** In die Spalte **Ziel** gehört die **Netzadresse des Zielnetzes** (192.168.2.0), nicht die Adresse des Nachbarrouters. 10.0.0.2 gehört in die Spalte **Nächstes Gateway**.

### Aufgabe 4

- **a)** 
1. Client → Server: **SYN, seq = 100**
2. Server → Client: **SYN-ACK, seq = 300, ack = 101**
3. Client → Server: **ACK, ack = 301** → Verbindung steht

- **b)** 
- Videotelefonie → **UDP**: Es muss schnell gehen, ein verlorenes Bild nachzuliefern käme zu spät.
- Online-Banking → **TCP**: Alles muss vollständig und korrekt ankommen.
- PDF-Download → **TCP**: Die Datei wäre sonst kaputt.
- Online-Spiel → **UDP**: niedrige Verzögerung ist wichtiger als jedes einzelne Paket.

- **c)** 
1. **DNS** übersetzt www.gym-talfeld.de in eine IP-Adresse (Port 53).
2. **ARP** findet die MAC-Adresse des Gateways im eigenen Netz.
3. **TCP-Handshake** zum Server.
4. **HTTPS** (über TCP, **Port 443**) überträgt die Webseite verschlüsselt. Die Pakete werden mit **IP** über Router weitergeleitet.

### Aufgabe 5

- **a)** **Stern**. Vorteil: Fehlersuche ist leicht, man kann einfach erweitern, ein kaputtes Kabel betrifft nur einen Rechner. Nachteil: Fällt der Switch aus, ist das ganze Netz tot.
- **b)** Es gibt viele Verbindungen zwischen den Knoten. Fällt eine aus, nimmt das Paket einen **anderen Weg**. Das ist sehr **ausfallsicher**, und die Last verteilt sich.

### Aufgabe 6

- **a)** 127.0.0.1 ist der **Rechner selbst** (Loopback). Das Paket verlässt den Rechner nie, also klappt der Ping sogar ohne Kabel.
- **b)** Der Rechner hat **keine Adresse zugeteilt bekommen** (z. B. kein DHCP-Server erreichbar) und sich selbst eine **Notadresse** gegeben.
- **c)** ARP findet zu einer bekannten **IP-Adresse** die passende **MAC-Adresse** im eigenen Netz. Vor dem ersten Ping kennt der Sender die MAC des Ziels noch nicht. Deshalb gibt es eine ARP-Anfrage und eine ARP-Antwort, also zwei Zeilen.
- **d)** 
- Der **Switch** verbindet Geräte **innerhalb eines Netzes** (Schicht 2, MAC-Adressen, hat selbst keine IP).
- Der **Router** verbindet **verschiedene Netze** (Schicht 3, IP-Adressen, **pro Schnittstelle eine eigene IP**, Weiterleitungstabelle).

---

## Warum so – was bringt Punkte – typische Fehler

| | |
|---|---|
| **Warum so** | Rechenaufgaben (Netzmaske, Routing) bringen die meisten Punkte und lassen sich nur durch Üben sichern. Theorie (Schichten, TCP/UDP) ist schnell gelernt. |
| **Was bringt Punkte** | Immer **begründen** („weil der Netzanteil gleich ist“), Netz- und Broadcastadresse nennen, die Tabelle in der richtigen Spalte ausfüllen, bei timeout **beide Richtungen** prüfen |
| **Typische Fehler** | 256 statt 254 Rechner · Router-Adresse in die Spalte *Ziel* · Gateway aus dem fremden Netz eingetragen · Rückroute vergessen · Switch auf Schicht 3 gesetzt · ack = x statt x + 1 |
