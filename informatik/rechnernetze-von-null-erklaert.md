---
pagetitle: Rechnernetze von null erklärt
---

# Rechnernetze – von null erklärt (mit dem Post-Vergleich)

Ziel: **den Zusammenhang verstehen**, damit du die Zusammenfassung des Lehrers nicht auswendig lernen musst. Erstellt 29.11.2026 für die Klausur am 30.11.
Lies es der Reihe nach. Jeder Abschnitt baut auf dem vorherigen auf.

---

## 0. Worum geht es überhaupt?

Die eine große Frage des Themas: **Wie kommt eine Nachricht von meinem Rechner zu einem anderen Rechner, vielleicht am anderen Ende der Welt?**

Alles auf dem Blatt (Schichten, IP, Router, TCP …) ist nur ein Teil der Antwort darauf. Am besten versteht man es mit einem Vergleich, den du kennst: **die Post**.

| Rechnernetz | Post |
|---|---|
| Rechner | Haus |
| Netz (z. B. dein Heimnetz, der Computerraum) | ein Ort / eine Straße |
| IP-Adresse | Postanschrift (Ort + Hausnummer) |
| Switch | Briefträger **innerhalb des Ortes** |
| Router | **Verteilzentrum** zwischen Orten |
| Gateway | **deine Postfiliale**: Dorthin bringst du alles, was in einen anderen Ort soll |
| Weiterleitungstabelle | Wegweiser im Verteilzentrum: „Post für Ort X → zum Zentrum Y“ |
| DNS | **Adressbuch**: Name → Anschrift |
| Port | **Name des Empfängers** im Haus (wer im Haus bekommt den Brief?) |
| TCP | **Einschreiben mit Rückschein** |
| UDP | **Postkarte**: einfach ab damit |

Wenn du diese Tabelle verstanden hast, hast du 70 % des Themas.

---

## 1. Die Adresse: IP-Adresse und Netzmaske

### Was ist eine IP-Adresse?
Jeder Rechner im Netz braucht eine Adresse, sonst weiß niemand, wohin die Daten sollen. Eine IPv4-Adresse sieht so aus: **192.168.10.37**. Das sind 4 Zahlen von 0 bis 255.

### Warum gibt es eine Netzmaske?
Eine Postanschrift hat zwei Teile: **Ort** und **Hausnummer**. Bei der IP-Adresse ist das genauso, nur steht es nicht dabei. Die **Netzmaske** sagt, wo der „Ort“ aufhört und die „Hausnummer“ anfängt:

```
IP-Adresse:   192 . 168 . 10  .  37
Netzmaske:    255 . 255 . 255 .   0
              └── Netzanteil ──┘  └ Hostanteil
                  („Ort“)          („Hausnummer“)
```

- Wo in der Maske **255** steht → dieser Teil gehört zum **Netz** (Ort).
- Wo **0** steht → dieser Teil ist die **Nummer des Rechners** (Host = Hausnummer).
- Kurzschreibweise: **/24** heißt „die ersten 24 Bit sind Netz“, also 255.255.255.0.

### Was folgt daraus? (drei Dinge, die immer abgefragt werden)

**a) Sind zwei Rechner im selben Netz?** → Netzanteil vergleichen.

- 192.168.10.**37** und 192.168.10.**50** (/24) → Netzanteil 192.168.10 gleich → **selber Ort**, sie können direkt miteinander reden.
- 192.168.**10**.37 und 192.168.**20**.37 → Netzanteil verschieden → **anderer Ort**, sie brauchen einen Router. Das gilt sogar, wenn sie am selben Switch hängen.

**b) Wie viele Rechner passen in das Netz?**

- Bei /24 bleibt die letzte Zahl für Rechner: 0 bis 255, das sind 256 Möglichkeiten.
- Zwei sind reserviert: **.0 = Netzadresse** (der Name des Ortes selbst) und **.255 = Broadcast** („an alle im Ort“).
- Also **256 − 2 = 254 Rechner**. Als Formel: 2⁸ − 2, weil die letzte Zahl 8 Bit hat.

**c) Besondere Adressen**

- **127.0.0.1** = „ich selbst“. Ein Ping dahin verlässt den Rechner nie.
- **192.168.x.x, 10.x.x.x, 172.16–31.x.x** = **private** Adressen. Sie gelten nur zu Hause oder in der Schule, wie Zimmernummern in einem Hotel.
- **169.254.x.x** = Notadresse: Der Rechner hat keine Adresse bekommen und sich selbst eine gegeben.

**IPv6:** Weil 4 Milliarden IPv4-Adressen nicht reichen, gibt es längere Adressen (128 Bit, hexadezimal geschrieben). Abkürzen: Führende Nullen weglassen, **eine** Folge von Null-Blöcken durch :: ersetzen.

---

## 2. Innerhalb eines Netzes: der Switch

**Situation:** Zwei oder mehr Rechner in einem Raum, alle im selben Netz (gleicher Netzanteil).

- Alle Rechner werden per Kabel an einen **Switch** angeschlossen. Das ist ein Verteiler mit vielen Buchsen.
- Der Switch ist der **Briefträger im Ort**: Er merkt sich, welcher Rechner an welcher Buchse hängt, und gibt die Daten genau dorthin.
- Dafür nutzt er nicht die IP-Adresse, sondern die **MAC-Adresse**. Das ist eine feste Nummer, die in jede Netzwerkkarte eingebaut ist, wie ein Name auf dem Klingelschild.
- Der Switch **kennt keine Netze** und hat **keine eigene IP-Adresse**. Er verbindet nur Geräte im selben Ort.

**ARP:** Der Sender kennt die IP-Adresse des Ziels, braucht für den Switch aber die MAC-Adresse. Also ruft er ins Netz: „Wer hat die IP 192.168.10.50? Sag mir deine MAC!“ Das Ziel antwortet. Das sind die **zwei ARP-Zeilen**, die du in Filius vor jedem ersten Ping siehst.

**Ping (ICMP):** „Bist du da?“ – „Ja!“. Der einfachste Test, ob ein Rechner erreichbar ist. Kommt keine Antwort, meldet Ping **timeout**.

---

## 3. Zwischen Netzen: Router, Gateway, Weiterleitungstabelle

**Situation:** Raum A hat das Netz 192.168.1.0/24, Raum B hat 192.168.2.0/24. Ein Rechner aus A will zu einem Rechner in B. Das sind **verschiedene Orte**, also reicht ein Switch nicht.

### Der Router

- Ein **Router** (in Filius: **Vermittlungsrechner**) verbindet **verschiedene Netze**. Er ist das **Verteilzentrum**.
- Er hat **mehrere Anschlüsse (Schnittstellen)**, für jedes Netz einen, und **an jedem Anschluss eine eigene IP-Adresse aus diesem Netz**. Zum Beispiel: Seite A 192.168.1.1, Seite B 192.168.2.1.
- Logisch: Der Router muss in **beiden Orten** eine Adresse haben, sonst könnten ihn die Rechner dort nicht erreichen.

### Das Gateway

- Jeder Rechner entscheidet beim Senden: **Ist das Ziel in meinem Netz?**
  - **Ja** → direkt über den Switch zustellen.
  - **Nein** → das Paket an das **Gateway** schicken.
- **Gateway ist kein Gerät, sondern eine Einstellung im Rechner**: die IP-Adresse des Routers **im eigenen Netz**. Also deine Postfiliale vor Ort.
- Rechner in A: Gateway **192.168.1.1**. Rechner in B: Gateway **192.168.2.1**.
- Typischer Fehler: das Gateway aus dem **anderen** Netz eintragen. Das kann der Rechner gar nicht erreichen.

### Die Weiterleitungstabelle (Routingtabelle)

- Hängen **zwei Router** hintereinander (A – R1 – R2 – B), muss R1 wissen: „Post für Netz B gebe ich an R2 weiter.“
- Genau das steht in der **Weiterleitungstabelle**, Zeile für Zeile:

| Ziel | Netzmaske | Nächstes Gateway | Über Schnittstelle |
|---|---|---|---|
| **welches Netz** (Netzadresse, z. B. 192.168.2.0) | 255.255.255.0 | **an wen** gebe ich es (Nachbarrouter) | über **welchen meiner Anschlüsse** |

- **Ziel = Netzadresse des Zielnetzes**, nicht der Nachbarrouter. Das ist der häufigste Fehler.
- **Standardroute 0.0.0.0 / 0.0.0.0** = „alles, wofür ich keine Zeile habe, geht hierhin“. So ist dein Router zu Hause eingestellt: alles ins Internet.
- **Rückweg!** Die Antwort muss auch zurückfinden. Fehlt bei R2 die Zeile nach Netz A, kommt die Anfrage zwar an, aber die Antwort bleibt hängen → **timeout**. Ein timeout sagt nur „keine Antwort“, nicht, auf welchem Weg es kaputt ist.

---

## 4. Namen statt Zahlen: DNS und DHCP

- **DNS** = Adressbuch: Du tippst **www.gym-talfeld.de**, dein Rechner fragt den DNS-Server: „Welche IP-Adresse hat das?“ Erst dann kann er senden.
- **DHCP** = Einwohnermeldeamt: Es **verteilt automatisch** IP-Adresse, Netzmaske, Gateway und DNS an neue Rechner. In Filius habt ihr das **von Hand** gemacht, um zu sehen, was DHCP sonst erledigt.

---

## 5. Wie wird gesendet? TCP, UDP, Ports

### Ports
Auf einem Rechner laufen viele Programme gleichzeitig (Browser, Spiel, Mail). Die IP-Adresse bringt das Paket zum **Haus** (Rechner), der **Port** zum richtigen **Bewohner** (Programm).
Feste Ports für Server: **80 HTTP · 443 HTTPS · 53 DNS · 25 SMTP (Mail) · 21 FTP**.

### TCP = Einschreiben

- Baut **zuerst eine Verbindung** auf (Handshake), nummeriert die Pakete, der Empfänger **bestätigt** jedes, Verlorenes wird **neu gesendet**.
- Dadurch **zuverlässig**, aber **langsamer**.
- Für alles, was **vollständig** ankommen muss: Webseiten, E-Mail, Dateien.

### UDP = Postkarte

- Sendet einfach los, **keine Bestätigung**, keine Reihenfolge.
- Dadurch **schnell**, aber **unzuverlässig**.
- Für alles, wo **Schnelligkeit** wichtiger ist: Videoanruf, Sprache, Onlinespiele. Ein nachgeliefertes Bild käme sowieso zu spät.

### Der Drei-Wege-Handschlag (TCP)
Wie der Anfang eines Telefonats:
1. Client: „Hallo, ich bin Nummer **x**“ → **SYN, seq = x**
2. Server: „Hab dich gehört (**x + 1**), ich bin Nummer **y**“ → **SYN-ACK, seq = y, ack = x + 1**
3. Client: „Hab dich auch gehört (**y + 1**)“ → **ACK, ack = y + 1** → Verbindung steht

Merke: **ack = Nummer der anderen Seite + 1** („bestätigt, das nächste bitte“).

---

## 6. Warum Schichten? (Das Gesamtbild)

Jetzt hast du alle Teile. Das **Schichtenmodell** ordnet sie nur: Jede Schicht hat **genau eine Aufgabe** und muss sich um den Rest nicht kümmern.

Post-Vergleich, beim Senden von **oben nach unten**:

| Schicht (TCP/IP) | OSI | Post | Rechnernetz | Gerät / Protokoll |
|---|---|---|---|---|
| **Anwendung** | 7–5 | Du schreibst den **Brief** | die Webseite, die Mail | HTTP(S), DNS, SMTP |
| **Transport** | 4 | Einschreiben oder Postkarte? An welchen **Bewohner**? | in Pakete teilen, Port | **TCP / UDP** |
| **Internet / Vermittlung** | 3 | **Anschrift** (Ort + Hausnr.) und Weg durch die Verteilzentren | IP-Adresse, Routing | **IP, Router** |
| **Netzzugang** | 2–1 | Briefträger im Ort, LKW, Straße | MAC-Adresse, Kabel, Funk | **Switch**, Ethernet, WLAN, Kabel |

- **Kapselung:** Jede Schicht steckt die Daten in **ihren eigenen Umschlag** (Header) mit ihren Infos: Port, dann IP-Adresse, dann MAC-Adresse. Beim Empfänger wird in umgekehrter Reihenfolge ausgepackt.
- **Gerät → Schicht:** Ein Gerät gehört zur **höchsten Schicht, deren Infos es liest**. Der Switch liest die MAC → Schicht 2. Der Router liest die IP → Schicht 3.
- Eselsbrücke OSI von 7 nach 1: „**A**lle **d**eutschen **S**tudenten **t**rinken **v**erschiedene **S**orten **B**ier“ = Anwendung, Darstellung, Sitzung, Transport, Vermittlung, Sicherung, Bitübertragung.

---

## 7. Alles zusammen: Was passiert, wenn du eine Webseite aufrufst?

Du tippst **https://www.gym-talfeld.de** in den Browser:

1. **DNS:** Dein Rechner fragt den DNS-Server nach der IP-Adresse der Seite.
2. **Selbes Netz?** Die Adresse liegt nicht in deinem Netz → das Paket geht ans **Gateway** (deinen Router).
3. **ARP:** Dein Rechner fragt nach der MAC-Adresse des Gateways.
4. **Switch:** bringt das Paket zum Router.
5. **TCP-Handshake** mit dem Webserver (SYN, SYN-ACK, ACK).
6. **Router → Router → …:** Jeder Router schaut in seine **Weiterleitungstabelle** und gibt das Paket weiter, quer durchs **Internet (Maschen-Topologie)**.
7. Der Webserver bekommt die Anfrage an **Port 443 (HTTPS)** und schickt die Seite zurück, ebenfalls über TCP, mit Bestätigungen.
8. Dein Browser setzt die Pakete zusammen und zeigt die Seite an.

Wenn du diese 8 Schritte erklären kannst, verstehst du das ganze Thema.

---

## 8. Topologien: Wie ist verkabelt?

Das ist nur die Frage, **wie die Kabel liegen**:

| Form | Bild | Vorteil | Nachteil |
|---|---|---|---|
| **Bus** | alle an einem Kabel | billig | Kabel kaputt → alles tot |
| **Ring** | jeder an zwei Nachbarn, im Kreis | gleichmäßige Last | eine Unterbrechung stört den Ring |
| **Stern** | alle an einem Switch | **Standard heute**, leichte Fehlersuche | Switch kaputt → alles tot |
| **Baum** | mehrere Sterne hierarchisch | übersichtlich, **Schulnetz** | ein Verteiler fällt aus → ein ganzer Ast tot |
| **Masche** | viele Querverbindungen | sehr ausfallsicher, **Internet** | teuer |

---

## 9. Was ihr in Filius gemacht habt (damit die Arbeitsblätter Sinn ergeben)

Ungefähre Reihenfolge: AB 1–3 kenne ich aus deinen Unterlagen (Ping und Schichten, zwei Räume mit Router). Die Schritte 4–5 sind aus der Zusammenfassung des Lehrers erschlossen.

| Schritt | Was ihr gebaut habt | Was man daran lernt |
|---|---|---|
| 1 | 2 Rechner + Kabel, IP eintragen, ping | IP-Adresse, Netzmaske, gleiches Netz |
| 2 | mehrere Rechner an einem **Switch** | Stern, Switch, ARP |
| 3 | **zwei Räume** mit unterschiedlichem Netz + **Vermittlungsrechner** | Router mit 2 Schnittstellen, **Gateway** eintragen |
| 4 | mehrere Router hintereinander | **Weiterleitungstabelle**, Rückweg, timeout |
| 5 | DNS-Server und Webserver | Namen statt Zahlen, Ports, TCP |

**Fehlersuche (Seite 3 des Lehrerblatts), jetzt verständlich:**
1. **Kabel** steckt? (sonst kommt gar nichts an)
2. Jeder Rechner hat eine **Adresse** und die richtige **Maske**?
3. Rechner, die direkt reden sollen, haben den **gleichen Netzanteil**?
4. **Gateway** = Router im **eigenen** Netz, auf **beiden** Seiten?
5. **Weiterleitungstabelle**: Zeile für jedes fremde Netz **und für den Rückweg**?

---

## Kurzversion (das Ganze in 8 Sätzen)

1. Jeder Rechner hat eine **IP-Adresse**. Die **Netzmaske** teilt sie in **Netz** (Ort) und **Host** (Hausnummer).
2. **Gleicher Netzanteil** → direkt über den **Switch** (Schicht 2, MAC-Adressen, ARP).
3. **Anderer Netzanteil** → ans **Gateway** = Router im eigenen Netz.
4. **Router** (Schicht 3) verbinden Netze, haben pro Anschluss eine IP und entscheiden mit der **Weiterleitungstabelle** (Ziel = Netzadresse, Rückweg nicht vergessen).
5. **DNS** übersetzt Namen in IP-Adressen, **DHCP** verteilt Adressen automatisch.
6. **Ports** führen zum richtigen Programm (80, 443, 53 …).
7. **TCP** = zuverlässig mit Handshake (Web, Mail), **UDP** = schnell ohne Kontrolle (Video, Spiele).
8. Das **Schichtenmodell** ordnet das alles: Anwendung → Transport → Internet → Netzzugang, jede Schicht packt ihren Umschlag drum (**Kapselung**).
