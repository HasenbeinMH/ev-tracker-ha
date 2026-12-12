# Changelog

## [3.9.8] - 2026-12-12

### Tarife verschiedener Anbieter vergleichen
- Neu: Vergleich ueber Anbieter hinweg – ein Tarif mit „nur Vergleich“ eines Anbieters, bei dem du kein eigenes Abo hast, wird gegen dein Abo gerechnet (z. B. EnBW M gegen Ionity und Aral pulse): Break-even, Diagramm, Monatstabelle und die Dashboard-Kachel „Lade-Abo“
- Verglichen werden die Ladungen beim Anbieter deines Abos, die Blockiergebuehr wie tatsaechlich bezahlt. Bei Abos bei mehreren Anbietern zaehlt ein Vergleichstarif eines dieser Anbieter nur beim eigenen Abo

## [3.9.7] - 2026-12-01

### Verbrauch passt zu den Kosten
- Behoben: „Verbrauch laut Wallbox/Ladesaeule“ zaehlte den Akkustand mit – zu den geladenen kWh kam, was der Akku im Monat netto hergab. Dadurch passte der Verbrauch nicht zu geladener Energie, Stromkosten und Kosten je 100 km (z. B. 116,7 kWh auf 603 km ergaben 21,4 statt 19,4 kWh/100 km). Er rechnet jetzt ueberall – Dashboard, Statistik, Fahrten, Berichte, Profil und geschaetzte Ladeverluste – nur mit den an Wallbox oder Ladesaeule gemessenen kWh. Den Verbrauch ohne Ladeverluste zeigt weiter „Verbrauch laut Auto-Akku“
- Neu: Monatsuebertrag beim Verbrauch – die erste Ladung im neuen Monat fuellt auf, was seit der letzten Ladung gefahren wurde; der Teil fuer die km im alten Monat zaehlt jetzt zum alten Monat (Beispiel: 80 km nach der letzten Novemberladung, 40 km bis zur Ladung mit 24 kWh am 3.12. – 16 kWh zaehlen zum November). Rechnet nur mit Wallbox-kWh und km je Tag (Kilometerstand-Sensor), braucht einzelne Ladungen; bei Heimladungen als Monatssumme entfaellt er. Stromkosten und geladene kWh bleiben beim Ladedatum. Die Fahrten-Seite zeigt den Uebertrag in einer eigenen Spalte, der Monatsbericht neben dem Verbrauch
- Bis zur ersten Ladung im neuen Monat wird der Uebertrag hochgerechnet: km nach der letzten Ladung bis Monatsende × bisheriger Ø des Monats – angezeigt mit ≈ und danach durch den echten Wert ersetzt. Der Monatsbericht geht dann mit vorlaeufigem Verbrauch raus; aendert die erste Ladung im neuen Monat den Verbrauch um mindestens 0,1 kWh/100 km, kommt der Bericht noch einmal als Korrektur
- Behoben: Monate, in denen nur die Grundgebuehr eines Ladetarifs anfiel (noch keine km), fehlten im Verlauf der Statistik ueber den gesamten Zeitraum und in der Ersparnis-Kurve des Jahresvergleichs – die Summen passten dort nicht zur Kraftstoff-Ersparnis

## [3.9.6] - 2026-11-10

### Schnellere Seiten
- Schneller: Dashboard, Akku, Energie, Profil, Statistik und Einstellungen laden rund ein Drittel schneller – das Dashboard liest seine Daten nur noch einmal statt dreimal, und die Einstellungen kommen aus einer Abfrage statt aus Dutzenden einzelner Datenbankzugriffe je Seite
- Intern: Die Tests laufen bei jeder Aenderung automatisch auf GitHub

## [3.9.5] - 2026-10-31

### Mehr Sicherheit im Add-on
- Sicherheit: Im Add-on nimmt der EV Tracker nur noch Anfragen ueber Home Assistant (Ingress) an – andere Add-ons im internen Netz kamen vorher ohne Anmeldung an die Oberflaeche. Ladungen aus Home Assistant (/api/ladung mit Token) kommen weiter direkt an
- Sicherheit: Zugangsdaten aendern (HA-Verbindung, Mail, Push-Token), Export mit Zugangsdaten, Einstellungen importieren, Backup wiederherstellen und Messdaten zuruecksetzen duerfen nur noch Administratoren von Home Assistant. Alle anderen Benutzer erfassen weiter Ladungen, Fahrten und Kosten
- Sicherheit: Namen von Anbietern, Fahrzeugen und Sensoren sowie Notizen werden ueberall als Text angezeigt – vorher konnte z.B. eine Notiz beim Bearbeiten einer Ladung oder ein Anbietername im Monatsbericht HTML einschleusen
- Behoben: Beim Bearbeiten einer Ladung war ein Anbieter mit & oder Anfuehrungszeichen im Namen nicht vorausgewaehlt
- Behoben: Das Einstellungs-Werkzeug (settings_tool.py) exportierte „ohne Secrets“ noch Mail-Passwort und Push-Token
- Darstellung: Besser lesbar – graue Texte heller (Kontrast etwa 6,5 : 1 statt 3,4 : 1), die Beschriftung der Dashboard-Kacheln 12 statt 10 px auf hellerem Grau (vorher nur 2,1 : 1), Einheiten 13 statt 11 px. Bricht eine Beschriftung um, stehen die Zahlen der Kacheln trotzdem auf einer Linie
- Hilfe: Was Benutzer ohne Admin-Rechte duerfen

## [3.9.4] - 2026-10-31

### Rekuperation im Diagramm, Fahrstatistik-Vorschlag
- Energie: Die Rekuperation steht im Verlauf als gruener Balken unter der Nulllinie derselben Saeule – vorher eine gestrichelte Linie, die bei nur einem Monat zu einem Punkt im Balken wurde
- Energie: Bei weniger als zwei Monaten im Zeitraum zeigt der Verlauf die einzelnen Tage; Tage unter 1 km fallen dort weg (sonst absurde Werte je 100 km). Gilt auch fuer das Diagramm im Dashboard
- Einstellungen: Ist das Modul Energie an und keine Fahrstatistik eingetragen, schlaegt die Seite passende Sensoren aus Home Assistant zum Uebernehmen vor
- Einstellungen: Fahrstatistik, Reichweite und Motor haben keine InfluxDB-Spalte mehr („nur aus Home Assistant“) – diese Werte liest der EV Tracker immer direkt aus Home Assistant, auch wenn eine Datenbank als Quelle eingestellt ist
- Behoben: In der Statistik stand die Ueberschrift km der Tabelle „Verbrauch aus dem Akkustand je Monat“ links statt ueber den Zahlen
- Hilfe: Modul Energie mit Beispiel der Entity-ID und Hinweis zur Datenquelle

## [3.9.3] - 2026-10-30

### Ladevorgaenge zaehlen wie in der Ladeliste
- Behoben: Statistik, Dashboard-Kachel und Monatsbericht zaehlten eine aus Home Assistant geschickte Ladung aus PV und Netz als zwei Ladevorgaenge (z. B. 8 statt 4), ebenso die importierte Monatssumme aus PV und Netz
- Jetzt zaehlen alle Stellen wie die Ladeliste: die Teile einer Ladung einmal

## [3.9.2] - 2026-10-30

### Verbrauch im laufenden Monat und Rundung im Profil
- Behoben: Verbrauch laut Wallbox/Ladesaeule im laufenden Monat zu hoch, wenn seit dem letzten Abruf geladen wurde – die Ladung zaehlte schon als geladene kWh, der Akkustand am Monatsende stand aber noch auf dem Wert davor (z. B. 21,7 statt 17,2 kWh/100 km)
- Im laufenden Monat nimmt die Akkustand-Korrektur jetzt den Akkustand von jetzt aus Home Assistant (hoechstens 5 Minuten alt, Wartezeit hoechstens 3 Sekunden); ohne Verbindung bleibt es beim Stand vom letzten Abruf
- Profil: Die Jahrestabelle zeigt kWh und Euro mit denselben Nachkommastellen wie das Dashboard
- Hilfe: Formel mit Akkustand-Korrektur jetzt auch auf Englisch

## [3.9.1] - 2026-10-30

### Ladeprofil mit genauen Ladezeiten
- Profil: Ladebeginn nach Uhrzeit und Ladungen nach Wochentag nutzen jetzt die aus Home Assistant geschickten Ladungen mit ihrem genauen Beginn (PV- und Netzteil zaehlen einmal)
- Ladungen aus dem Akkustand zaehlen nur noch, wenn keine geschickte Ladung in ihrem Zeitraum beginnt – sie sind nur so genau wie der Abfragetakt des Autos (z. B. 30 Minuten) und erst erkannt, wenn danach wieder gefahren wurde; bisher fehlte so z. B. die Ladung von heute
- Der Hinweis unter den Diagrammen nennt, wie viele Ladungen genau und wie viele aus dem Akkustand stammen; Hilfe angepasst

## [3.9.0] - 2026-10-30

### Module, Energie-Aufteilung und Fahrtenbuch
- Neu: Einstellungen → Module – Akku, Profil, Leasing, Energie und Fahrtenbuch einzeln ein- und ausschalten. Ein ausgeschaltetes Modul verschwindet aus Menue, Dashboard, Einstellungen, Bericht und naechtlichem Abruf; gespeicherte Daten bleiben erhalten
- Neues Modul Energie: wofuer das Auto den Strom braucht – Antrieb, Klima, Bordelektronik, Batteriepflege und Rekuperation, aus der taeglichen Fahrstatistik des Autos (z. B. Kia/Hyundai). Anteile, kWh/100 km je Monat, Kosten je Verbraucher, Standverbrauch, Klima im Sommer gegen Winter; dazu Dashboard-Kacheln, ein Diagramm, eine Zeile in Statistik und Monatsbericht
- Neues Modul Fahrtenbuch: einzelne Fahrten mit Start, Ziel, km, Akku und kWh, Kategorie und Notiz, CSV-Export. Pausen unter der einstellbaren Grenze (Standard 30 Minuten) unterbrechen keine Fahrt. Den Standort – vom Auto oder vom Handy – schreibt der EV Tracker selbst mit; das Profil wertet die Fahrten mit aus
- Akku: Reichweite im eigenen Nutzungsfenster, einstellbar (Standard 80 → 20 %), mit Vorschlag aus dem gemessenen Ladefenster – auf der Akku-Seite und in der Dashboard-Kachel
- Neue optionale Sensoren: Taegliche Fahrstatistik, Standort und Motor/Zuendung – sie erscheinen in der Sensor-Tabelle, sobald ihr Modul an ist
- Behoben: Der Sensor „Reichweite laut Auto“ hatte den Beispielwert sensor.kia_ev3_ev_range als Vorgabe – liefert der eingetragene Sensor keinen Wert, zeigt die Akku-Seite jetzt „Sensor pruefen“
- Einstellungen: Der Token fuer Ladungen aus Home Assistant steht verdeckt da wie die Passwoerter; 👁 blendet ihn ein, „Kopieren“ funktioniert weiter
- Hilfe: neue Abschnitte Module, Energie und Fahrtenbuch
- Neue Tests module_test.py, energie_test.py und fahrtenbuch_test.py

## [3.8.1] - 2026-10-30

### Eine Zeile je Ladung
- Ladevorgaenge: Eine Heimladung aus PV und Netz steht jetzt als eine Zeile mit Summe, Mischpreis und PV-Anteil – fuer aus Home Assistant geschickte Ladungen ebenso wie fuer die importierten Monatssummen
- Mit dem Pfeil vor dem Datum klappen die Teile PV und Netz auf und lassen sich dort einzeln bearbeiten; der Papierkorb in der Summenzeile loescht beide Teile
- Neuer Test laden_liste_test.py

## [3.8.0] - 2026-10-29

### Akku-Gesundheit, Reichweite, Leasing und Nutzungsprofil
- Neue Seite Auswertung → Akku: Akku-Gesundheit (SoH), nutzbare Kapazitaet, Alterung je Jahr, Ladezyklen, Ladefenster und Reichweite
- SoH aus drei Quellen, gemessene Werte gehen vor: von Hand eingetragen (Werkstatt, OBD-App, Akku-Zertifikat – mit Aendern und Loeschen), optionaler SoH-Sensor aus Home Assistant oder grob geschaetzt aus Wallbox-kWh und Akkustand mit sichtbarer Spanne. Ein von Hand eingetragener Wert eicht die Schaetzung
- Alterung mit Vergleichskurve (Ø 1,8 % je Jahr ab Erstzulassung) und Prognose des SoH zum Ende der Akku-Garantie (Standard 8 Jahre bzw. 160.000 km, einstellbar)
- Vollzyklen je Monat und gesamt, Ø Akkustand vor und nach dem Laden, Anteil der Ladungen bis ≥ 95 % und ab unter 20 % – aus den vorhandenen Fahrtabschnitten, auch rueckwirkend
- Reichweite bei 100 % und fuer 80 → 10 % je Monat, Sommer gegen Winter, Prognose fuer die naechsten zwoelf Monate und – bei einem Fahrzeug – der Akkustand jetzt mit der Reichweite laut Auto
- Neue Seite Auswertung → Profil: km je Wochentag, Tage nach Strecke, wie viel Akku an 95 % der Fahrtage reicht, wann und wo geladen wird, dazu die Entwicklung ueber die Jahre (je Jahr eine Linie von Januar bis Dezember und eine Jahrestabelle)
- Leasing-Kilometer: Vertrag unter Einstellungen → Leasing, Soll gegen gefahren mit Prognose bis Vertragsende und Mehr- oder Minder-km in Euro – auf der Seite Fahrten, als Dashboard-Bereich und im Monatsbericht
- Neue Dashboard-Kacheln (anfangs aus): Akku-Gesundheit, Reichweite und Vollzyklen
- Neue optionale Sensoren: Reichweite laut Auto und Akku-Gesundheit (SoH). Der naechtliche Abruf merkt sich zusaetzlich die km je Tag; fuer die Vergangenheit per Knopf „Gesamte Historie aus Home Assistant neu berechnen“ unter Fahrten
- Hilfe: neue Abschnitte Akku, Profil und Leasing mit allen Formeln
- Neue Tests akku_test.py, profil_test.py und leasing_test.py

## [3.7.0] - 2026-10-26

### Ladeverluste in Prozent und Euro
- Neu in der Statistik: „Ladeverluste (geschaetzt)“ in Prozent und „davon Ladeverluste“ in Euro – 1 − Verbrauch laut Auto-Akku ÷ Verbrauch laut Wallbox/Ladesaeule, aus den Monaten mit beiden Werten. Ueber 35 % gilt als Messfehler und wird nicht angezeigt
- Hinweis unter der Vergleichstabelle: Stromkosten und Ersparnis rechnen mit den an Wallbox oder Ladesaeule bezahlten kWh, die Ladeverluste sind darin also schon enthalten
- Kenntlich gemacht: Die Kacheln fuer Stromkosten, Ersparnis, Ø Verbrauch und Ø Strompreis im Dashboard tragen eine Fussnote ¹ und einen Tooltip – gerechnet mit den an Wallbox oder Ladesaeule bezahlten kWh, inkl. Ladeverluste; dasselbe als Hinweis im Mail-Bericht, dort heisst die Zeile jetzt „Verbrauch laut Wallbox/Ladesaeule“
- Hilfe: Formel der Ladeverluste und Vergleichswerte aus ADAC-Messungen (Wallbox etwa 5–10 %, wenig Leistung 9–13 %, Haushaltssteckdose 15–25 %, Schnellladen 5–15 %)
- Behoben: Der Verbrauch auf der Seite Fahrten rechnete noch ohne die Aenderung des Akkustands

## [3.6.4] - 2026-10-25

### Menues auf dem Handy wieder bedienbar
- Behoben: Auf dem Handy lagen die aufgeklappten Untermenues unter den Menuepunkten der naechsten Zeile – ein Tipp auf z. B. „Ladetarife“ traf stattdessen „Verwaltung“ oder „Hilfe“
- Auf schmalen Bildschirmen klappt das Untermenue jetzt ueber die volle Breite unter der ganzen Menueleiste auf, mit etwas groesseren Eintraegen zum Antippen
- Auf Touch-Geraeten oeffnen und schliessen sich die Menues nur noch per Tipp – ein zuvor angetipptes Menue bleibt nicht mehr offen und liegt nicht mehr ueber dem naechsten

## [3.6.3] - 2026-10-24

### Klarere Namen fuer die beiden Verbrauchswerte
- „Verbrauch laut Ladung“ heisst jetzt „Verbrauch laut Wallbox/Ladesaeule“, „Verbrauch laut Akku“ heisst „Verbrauch laut Auto-Akku“ – in Statistik, Diagrammen, Fahrten und Hilfe
- Damit ist klar, wo gemessen wird: an der Wallbox bzw. der oeffentlichen Saeule (mit Ladeverlusten) oder am Akkustand des Autos (ohne)

## [3.6.2] - 2026-10-24

### Verbrauch beruecksichtigt den Akkustand
- Behoben: „Verbrauch laut Ladung“ war zu niedrig (oder zu hoch), wenn der Akku am Ende des Zeitraums leerer (oder voller) war als am Anfang – z. B. Auto mit 96 % uebernommen, nach 109 km nur bis 80 % nachgeladen: 9,1 statt richtig etwa 21 kWh/100 km
- Jetzt fliesst die Aenderung des Akkustands mit ein: (Akkustand Monatsanfang − Monatsende) ÷ 100 × Akkukapazitaet kommt zu den geladenen kWh dazu – in Statistik, Verbrauchsdiagramm und Berichten. Die Prognose aus der Simulation bleibt unveraendert
- Den Akkustand am Monatsanfang und -ende merkt sich der naechtliche Abruf (Batterie-Sensor aus den Einstellungen); aeltere Monate bekommen ihn mit dem Knopf „Gesamte Historie aus Home Assistant neu berechnen“ auf der Seite Fahrten. Ohne Batterie-Sensor rechnet die App wie bisher
- Behoben: Bei einem neu in Home Assistant eingebundenen Auto fehlte der erste Fahrtabschnitt in „Verbrauch laut Akku“

## [3.6.1] - 2026-10-18

### Keine doppelten Monatssummen mehr
- Behoben: Zeitraum-Import und naechtlicher Abruf erkannten die Monatssumme des anderen nicht – derselbe Monat stand dann zweimal als „Privat – PV“ bzw. „Privat – Netzbezug“ in der Datenbank und zaehlte doppelt (gemeldet: PV im August zweimal 92 kWh)
- Jetzt gibt es je Monat, Anbieter und Fahrzeug nur eine importierte Monatssumme: jeder Import ersetzt sie, egal welcher sie angelegt hat; von Hand erfasste Ladungen bleiben unberuehrt
- Ein in der Import-Vorschau von Hand geaenderter Wert traegt die Notiz „von Hand“ und wird vom naechtlichen Abruf nicht ueberschrieben
- Einmalig beim Start: vorhandene doppelte Monatssummen werden entfernt – behalten wird ein von Hand geaenderter Wert, sonst der zuletzt angelegte. Vorher Sicherung als vor_bereinigung_….db im Datenordner, jede Aenderung steht im Importprotokoll
- Neuer Test monatssumme_test.py

## [3.6.0] - 2026-10-18

### Diagnose-Paket
- Neu auf der Backup-Seite: Diagnose-Paket fuer Importprobleme – eine ZIP-Datei mit Datenbank, Importprotokoll und den Rohdaten der eingetragenen HA-Sensoren (Stundenwerte der letzten drei Monate, Werte um jeden Monatswechsel). Erst damit laesst sich nachvollziehen, wie ein Monatswert zustande kam
- In der Datenbank-Kopie sind HA-Token, Passwoerter und Mail-Adressen geleert
- Mit Fehlerbeschreibung per Mail an den Support: der Knopf laedt das Paket herunter und oeffnet das Mailprogramm mit fertiger Vorlage; die ZIP-Datei haengt man selbst an
- Behoben: der Einstellungs-Export „Ohne Token/Passwort“ enthielt das Mail-Passwort
- Neuer Test diagnose_test.py

## [3.5.4] - 2026-10-13

### Klarere Hinweise
- Sensor pruefen und Hilfe: verstaendlicherer Hinweis zu „⚠ HA“ – der Monatswert von Home Assistant ist zu hoch, wenn der Sensor kurz auf 0 fiel; die App rechnet mit dem tatsaechlichen Anstieg des Zaehlers

## [3.5.3] - 2026-10-13

### Sensor pruefen uebersichtlicher
- Sensor pruefen: Spalten, die der Import fuer den Sensor nicht nutzt, sind ausgegraut, mit Erklaerung darunter (z.B. ist der Mittelwert eines Zaehlers nur der durchschnittliche Zaehlerstand – genutzt wird er nur fuer den Kraftstoffpreis)
- Vereinfacht: Auswahl „Zaehlerart“ und Knopf „Aus evcc uebernehmen“ wieder entfernt – Resets und Aussetzer bei PV, Netz und Kosten werden immer automatisch erkannt, einstellen muss man nichts

## [3.5.2] - 2026-10-12

### Aussetzer bei fortlaufenden Zaehlern
- Fortlaufende Zaehler mit kurzen Aussetzern (z.B. evcc-Neustart meldet kurz 0): HA bucht bei total_increasing jedes Mal den ganzen Stand noch einmal auf die Langzeitstatistik (gemeldet: 563 statt rund 55 kWh) – mit Zaehlerart Automatisch gelten jetzt die Zaehlerstaende, wenn die Statistik mehr ergibt, als sie erklaeren
- Aussetzer ueber mehrere Werte (0, 0, dann wieder der alte Stand) zaehlen nicht als Reset
- Sensor pruefen zeigt den verworfenen Statistikwert („⚠ HA: …“) mit Erklaerung
- Test zaehler_test.py erweitert

## [3.5.1] - 2026-10-12

### Zaehler mit Reset und evcc
- Zaehler, die taeglich, monatlich oder jaehrlich auf 0 springen (z.B. evcc „…_monatlich“, Verbrauchszaehler-Helfer), werden richtig gerechnet: Summe der Zuwaechse statt „Stand am Monatsende minus Vormonat“ (vorher z.B. 50,21 − 32,85 = 17,36 statt 50,21 kWh) – in der HA-Statistik, im History-Fallback und bei allen Datenbanken
- Einstellungen → Sensoren: neue Spalte „Zaehlerart“ fuer PV, Netz und Kosten – Automatisch (Standard, erkennt Resets; kurze Aussetzer auf 0 zaehlen nicht), Fortlaufend oder Wird zurueckgesetzt
- Neuer Knopf „⚡ Aus evcc uebernehmen“: sucht die evcc-Sensoren in Home Assistant und schlaegt sie samt Zaehlerart fuer die Sensorzeilen vor
- Sensor pruefen zeigt die Zaehlerart und markiert Monate mit Reset (↺); das Importprotokoll vermerkt verrechnete Resets
- Hilfe DE/EN, Uebersetzungen, neuer Test zaehler_test.py

## [3.5.0] - 2026-10-06

### Erstzulassung und Gebrauchtwagen
- Einstellungen → Anschaffung: Erstzulassung, bei Gebrauchtwagen das Datum der Zulassung auf den Halter, und der km-Stand bei Kauf (je Fahrzeug)
- KFZ-Steuer-Ersparnis, Monate und Amortisation zaehlen erst ab der Zulassung – der Zulassungsmonat tagesgenau anteilig, Monate und Daten davor gar nicht (z.B. „KFZ-Steuer anteilig fuer 7,5 Monate“); im Simulationsmodus gilt die Zulassung nicht
- Kaufmonat: km = Kilometerstand am Monatsende − km-Stand bei Kauf – ohne die km des Vorbesitzers, auch wenn der Sensor vorher keinen Wert hatte
- Steuerseite: Vorschlag fuer den ersten steuerpflichtigen Monat des E-Autos aus der Erstzulassung (10 Jahre, laengstens bis Ende 2035)
- Hilfe DE/EN, Uebersetzungen, neuer Test zulassung_test.py

## [3.4.2] - 2026-10-04

### Ladungen ohne km
- Dashboard: Hinweis, wenn ein Monat Ladungen, aber noch keine km hat – dort sind Kraftstoff-Ersparnis und Kosten je km unvollstaendig (typisch am Monatsanfang bis zum naechsten Abruf)
- Ladungen aus Home Assistant: beim Empfang werden die km des Monats sofort mit abgerufen (hoechstens alle 10 Minuten, nur mit automatischem Abruf) statt erst in der Nacht; Ergebnis im Importprotokoll
- Hilfe ergaenzt; neuer Test km_test.py

## [3.4.1] - 2026-10-04

### Für alle Benutzer sichtbar
- Der Eintrag „EV Tracker“ in der Seitenleiste ist jetzt für alle Benutzer von Home Assistant sichtbar, nicht nur für Admins (`panel_admin: false`). Die Add-on-Optionen kann weiterhin nur ein Admin ändern

## [3.4.0] - 2026-10-03

> ⚠️ **VOR DEM UPDATE UNBEDINGT EIN BACKUP ANLEGEN!**
>
> Wer von 2.13 oder aelter kommt, bekommt mit einem Schritt acht Versionen auf einmal – darunter den groessten Umbau bisher (3.0.0 "Mehrere E-Autos", neue Datenbankstruktur). Bitte vorher sichern:
> - **Home Assistant:** Einstellungen → System → Sicherungen → "Sicherung erstellen" (mit dem EV Tracker Add-on), oder im Update-Dialog den Haken "Sicherung erstellen" setzen
> - **zusaetzlich** im EV Tracker unter Backup die Datenbank herunterladen und aufbewahren
>
> Ohne Sicherung gibt es keinen Weg zurueck auf eine aeltere Version: nach dem Umschalten auf "Mehrere Fahrzeuge" kann eine Version vor 3.0 die Datenbank nur noch lesen.

### Dashboard anpassen
- Dashboard: Knopf "✏ Anpassen" neben der Zeitraumauswahl – Kacheln, Diagramme und ganze Abschnitte ein- und ausblenden und anordnen (Pfeile oder Ziehen), Diagramme schmal oder breit; "Standard" stellt die urspruengliche Anordnung wieder her
- Die Anordnung gilt fuer die ganze App (alle Fahrzeuge, alle Geraete) und wird mit den Einstellungen gesichert. Ohne Anpassung sieht das Dashboard aus wie bisher
- Neue waehlbare Kacheln: Gesamt-Ersparnis, Ladevorgaenge, Stromkosten, Kosten des Vergleichs-Verbrenners, Ø Verbrauch, Ø Strompreis, Stromkosten und Ersparnis je 100 km, PV-Anteil
- Neuer waehlbarer Abschnitt "Lade-Abo": Break-even der Lade-Abos mit Fortschrittsbalken fuer den laufenden Monat
- Hilfe: Abschnitt "Dashboard anpassen" (Deutsch und Englisch); neuer Test dashboard_test.py

## [3.3.0] - 2026-10-03
### Lohnt sich das Abo? Schneller nachtragen
- Laden: nach "Hinzufuegen" bleiben Datum, Anbieter, Typ und kW (bei mehreren Fahrzeugen auch das Fahrzeug) stehen, der Cursor steht in kWh – mehrere Ladungen eines Monats lassen sich zuegig nachtragen
- Ladetarife: neuer Haken "nur Vergleich" fuer Tarife, die man nicht hat – z. B. der Ad-hoc-Preis ohne Abo oder ein anderes Abo desselben Anbieters. Sie kosten nichts und belegen keine Preise vor
- Neuer Abschnitt "Lohnt sich das Abo?" je Anbieter: Break-even in kWh je Monat mit Fortschrittsbalken fuer den laufenden Monat, Monatstabelle mit den Kosten mit Abo und mit jedem Vergleichstarif (AC/DC getrennt, Grundgebuehr anteilig, Blockiergebuehr wie bezahlt), Ersparnis bisher und Diagramm der aufsummierten Kosten im laufenden Monat
- Hilfe: Abschnitt "Lohnt sich das Abo?" mit Formeln und Beispiel (Deutsch und Englisch)
- Neuer Test ladetarife_test.py

## [3.2.0] - 2026-10-02
### Amortisation des Mehrpreises
- Neu: Einstellungen → Anschaffung – Amortisation: Kaufpreis des E-Autos, Preis eines vergleichbaren Verbrenners und Foerderung; daraus der Mehrpreis. Je Fahrzeug; ohne Kaufpreis bleibt alles wie bisher
- Dashboard: Abschnitt "Amortisation des Mehrpreises" – wie viel Prozent die Gesamt-Ersparnis (Kraftstoff, KFZ-Steuer, THG) schon hereingeholt hat, Fortschrittsbalken und Kurve der aufsummierten Ersparnis gegen den Mehrpreis
- Prognose aus der durchschnittlichen Ersparnis der letzten 12 abgeschlossenen Monate: voraussichtlicher Monat der Amortisation, gestrichelt im Diagramm; nach Erreichen "Amortisiert seit" mit dem Betrag im Plus
- Immer ueber den gesamten Zeitraum, unabhaengig von der Zeitraumauswahl; bei mehreren Fahrzeugen in der Gesamtsicht die Summe aller Fahrzeuge mit Kaufpreis
- Hilfe: neuer Abschnitt Amortisation mit Formeln und Beispiel (Deutsch und Englisch)
- Neuer Test amortisation_test.py

## [3.1.0] - 2026-10-02
### Sprachumschaltung Deutsch / Englisch
- Neue Einstellung "Sprache / Language" (Einstellungen → Berechnungsparameter) und Umschalter DE | EN oben rechts in der Navigationsleiste – eine Sprache fuer die ganze App, gilt fuer alle Fahrzeuge
- Standard bleibt Deutsch: nach dem Update sieht niemand eine Aenderung
- Englisch (britisch) fuer Oberflaeche, Menues, Meldungen, Diagramme, Monats- und Jahresbericht per Mail und die Hilfe (eigene englische Hilfeseite mit denselben Abschnitten)
- Zahlen und Datum bleiben auch auf Englisch im deutschen Format (1.234,56 · 31.12.2026)
- Nicht uebersetzt werden gespeicherte Texte (Anbieter, Notizen wie "Privat – PV"), das Importprotokoll und dieses Aenderungslog
- Vorlagen: PV-Anteil jetzt auch ganz ohne YAML ueber Helfer in der Oberflaeche (vorlagen/oberflaeche/README.md: drei Template-Helfer, zwei Integral-Helfer) – gleiche Sensoren wie das Paket; fehlt der Netzwert, zaehlt die Ladung vorsichtig als Netz. Fuer die Sensoren gibt es bewusst keinen Blueprint (Template-Blueprints nur per YAML, Integral nicht moeglich)
- Einrichtung und Hilfe nennen die Sprachwahl; Plural "Monat/Monate" und aehnliche Stellen sauber getrennt
- Neuer Test i18n_test.py: jeder Text hat eine Uebersetzung, alle Seiten laden in beiden Sprachen, alle Skripte gueltig, Deutsch unveraendert gegenueber 3.0, keine deutschen Woerter in der englischen Oberflaeche, Bericht auf Englisch; Werkzeug i18n/pruefen.py

## [3.0.0] - 2026-10-02
### Mehrere E-Autos
- Einstellungen → Fahrzeuge: Schalter "Ein Fahrzeug / Mehrere Fahrzeuge". Standard bleibt "Ein Fahrzeug" – dann sieht und rechnet alles genau wie bisher, an Daten und Einstellungen aendert sich nichts
- Mehrere Fahrzeuge: je Auto eigene km, Ladungen, Akku-Verbrauch, THG, Instandhaltung, Versicherung, KFZ-Steuer, Vergleichs-Verbrenner, Bild und Kilometer-/Batteriesensor; Stromtarif, Kraftstoffpreise und PV-Preis gelten fuer alle
- Umschalter oben rechts: einzelnes Fahrzeug oder "Alle Fahrzeuge" – die Gesamtsicht rechnet jedes Auto mit seinen eigenen Vergleichswerten und addiert, mit Tabelle je Fahrzeug; Verbrauch und Preise aus den Summen, nie gemittelt. Monats- und Jahresbericht mit Abschnitt je Fahrzeug
- Heimladung je Fahrzeug waehlbar: gemeinsame Wallbox (Monatssumme nach km verteilt), gemeinsame Wallbox mit Einzelladungen per Push (Rest nach km), gemeinsame Wallbox mit Zuordnung ueber den Akkustand (jede Wallbox-Stunde dem Auto, dessen Akkustand gerade stieg; Rest nach km) oder eigene Zaehler. Gemeinsame Ladetarife: Grundgebuehr nach km verteilt
- Push-Schnittstelle, Vorlage ev_ladung_senden.yaml und Blueprint: optionales Feld "fahrzeug" (id oder Name); Blueprint mit "Laedt dieses Auto?" fuer eine gemeinsame Wallbox
- Umschalten auf "Mehrere" legt vorher eine Sicherung an (vor_mehrere_fahrzeuge_….db) und stellt zwei Tabellen in einer Transaktion um – mit Pruefsummen, bei Abweichung wird zurueckgerollt
- Zurueck auf "Ein Fahrzeug" loescht nie Daten: die anderen Fahrzeuge werden nur ausgeblendet, nichts mehr importiert, Push-Ladungen fuer sie abgelehnt. Loeschen nur ausdruecklich mit Namenseingabe und Sicherung
- Achtung: nach dem Umschalten auf "Mehrere" kann eine Version vor 3.0 die Datenbank nur noch lesen – zurueck ueber die Sicherung. Wer bei einem Fahrzeug bleibt, ist nicht betroffen
- Einstellungs-Export/-Import mit Fahrzeugliste; ein Import mit "Mehrere" baut die Datenbank vorher um (mit Sicherung)
- Hilfe: neuer Abschnitt "Mehrere Fahrzeuge", Einrichtung und FAQ ergaenzt; Kontaktadresse ev-tracker@email.de unter "Unterstuetzen"
- Neue Tests: fahrzeuge_test.py (Umschalten, Gesamtsicht, Verteilung, Push, Ausblenden, Loeschen, Abbruch des Umbaus, sichtbarer Text wie 2.16), migrationstest.py und oberflaeche_test.py (Browser) erweitert

## [2.16.0] - 2026-10-02
### Schutz vor Downgrade, Versicherungstest datumsunabhaengig
- Vorbereitung fuer mehrere Fahrzeuge: die Datenbank merkt sich ihren Struktur-Stand. Stammt sie aus einer neueren Version des EV Trackers, wird sie nur lesend geoeffnet – Seiten bleiben sichtbar, aber nichts wird gespeichert, importiert oder per Mail verschickt. Schuetzt vor still falschen Zahlen nach einem Downgrade
- Orangefarbenes Banner "Nur lesbar" mit Hinweis: neue Version installieren oder unter Backup eine Sicherung wiederherstellen (das Wiederherstellen bleibt erlaubt)
- Ladungen aus Home Assistant werden in diesem Zustand mit Fehlermeldung abgelehnt (HA zeigt eine Benachrichtigung) – sie fehlen nicht, der naechste Abruf in der neuen Version zaehlt sie mit
- Hilfe → Backup: Abschnitt zum Zustand "Nur lesbar"
- Funktionstest: Pruefung der hochgerechneten Jahres-km (Versicherung) haengt nicht mehr vom heutigen Datum ab

## [2.15.0] - 2026-10-02
### Vorlagen fuer die configuration.yaml und als Blueprint
- Alle Home-Assistant-Vorlagen gibt es zusaetzlich zum Einfuegen in die configuration.yaml (vorlagen/configuration_yaml/) – ohne Pakete einzurichten
- sensor und automation stehen dort unter eigenem Schluessel ("sensor ev_tracker:", "automation ev_tracker:") und vertragen sich mit vorhandenen Eintraegen; bei template, input_number usw. zeigt ein Kommentar, wie man an einen vorhandenen Schluessel anhaengt
- Die Fassungen werden aus den Paketen erzeugt (configuration_yaml/quellen/bauen.py), der Vorlagentest prueft, dass sie aktuell und inhaltsgleich sind
- Neu: Blueprint "EV Tracker – Ladung senden" mit Import-Button – Sensoren, Adresse und Token per Auswahlfeld, Ladeerkennung direkt an der Wallbox-Leistung, Zaehlerstaende in einem Text-Helfer statt vier Helfern; dazu ein rest_command ohne Platzhalter

## [2.14.0] - 2026-10-02
### KFZ-Steuer fuer das E-Auto
- Steuer & THG: neue Eingabe "KFZ-Steuer E-Auto" – Jahresbetrag und erster steuerpflichtiger Monat, fuer die Zeit nach Ende der Steuerbefreiung
- Die E-Auto-Steuer wird ab diesem Monat anteilig nach Monaten von der Steuer-Ersparnis abgezogen – auf Dashboard, Statistik und in der Gesamt-Ersparnis; fruehere Zeitraeume bleiben unveraendert
- Statistik-Vergleich: Zeile "davon KFZ-Steuer E-Auto", sobald in einem der Zeitraeume Steuer anfaellt
- Hilfe: Formeln zur Steuer-Ersparnis aktualisiert; veralteter Hinweis "Jahreswert ohne Zeitanteilung" entfernt

## [2.13.0] - 2026-09-27
### Rechnungsimport: Tesla Supercharger
- Neues Rechnungsformat: Tesla Supercharger – Datum, Betrag brutto, Ladeleistung und Standort; Ladetyp DC
- Rechnungen mit Minutenpreis nach Leistungsstufen (z.B. Oesterreich: "Stromgebuehr – Stufe 3, 1,01 €/min") weisen keine kWh aus: die Stufen stehen in der Notiz, die kWh bleiben in der Vorschau leer und werden eingetragen; ct/kWh rechnet der Import aus Betrag und kWh
- Ist in Home Assistant am selben Tag eine noch nicht erfasste Ladung im Akkustand erkennbar, schlaegt die Vorschau deren kWh als Schaetzung vor
- Vorgaenge ohne kWh werden in der Vorschau am gleichen Betrag am selben Tag als bereits importiert erkannt

## [2.12.1] - 2026-09-26
### Statistik: Ersparnis je 100 km, Summen ohne Wertung
- Statistik-Vergleich: neue Zeile "Ersparnis je 100 km" (auch in Prognose gegen tatsaechlich)
- Summen, die mit der Strecke und der Laenge des Zeitraums wachsen (Stromkosten, Kraftstoff-Ersparnis, THG-Ertrag, Gesamt-Ersparnis, CO2), bleiben ohne gruen/orange – gewertet werden nur streckenunabhaengige Werte wie Verbrauch, Kosten und Ersparnis je 100 km und Strompreis

## [2.12.0] - 2026-09-26
### Grundgebuehr der Ladetarife in allen Kosten
- Die Grundgebuehr eines Ladetarifs fliesst jetzt in Stromkosten, Ø Strompreis, Kosten je 100 km und Ersparnis ein – auf Dashboard, Statistik, in den Berichten und in der Kostenverteilung nach Anbieter
- Anteilig nach Tagen, wenn der Tarif mitten im Monat beginnt, endet ("gueltig bis") oder durch einen neuen Eintrag abgeloest wird; gerechnet bis zum laufenden Monat, auch in Monaten ohne Ladung
- Die Gebuehr zaehlt nicht als Ladevorgang und veraendert den Verbrauch nicht; im Simulationsmodus gibt es keine Gebuehren
- Ladetarife: Monate mit anteiliger Grundgebuehr sind markiert; Hilfe und Seitentext erklaeren die Rechnung

## [2.11.0] - 2026-09-26
### Rechnungsimport: neue Anbieter und Hinweise in der Vorschau
- Neue Rechnungsformate: Shell Recharge (Transaktionsbeleg), vaylens (Zahlungsbeleg beim Ad-hoc-Laden), reev/REHAU und die neue EWE-Go-Rechnung mit "Ladevorgangsuebersicht" (netto -> brutto, Ladeart AC/DC)
- Vorschau zeigt Hinweise zur ganzen Rechnung: kein Ladevorgang erkannt, Anbieter unbekannt, nur Monatssumme, Summe der Vorgaenge weicht vom Rechnungsbetrag ab; bei Charge myHyundai je Laenderrechnung, welcher Betrag keinem Ladevorgang zugeordnet ist (z.B. Grundgebuehr IONITY Pro)
- Warnung je Zeile: Datum fehlt oder in der Zukunft, ungewoehnlicher Preis (unter 15 oder ueber 120 ct/kWh), mehr als 150 kWh, Betrag 0 €, Standardpreis angenommen, bereits importiert
- Unbekannte Rechnungen erscheinen als "Unbekannt" statt faelschlich als EnBW mit pauschal 49 ct/kWh
- Behoben: bei EnBW-Rechnungen mit mehreren Vorgaengen bekam ein Vorgang den Betrag der naechsten Zeile
- Anbieter aus einer importierten Rechnung werden in die Anbieterliste aufgenommen

## [2.10.1] - 2026-09-26
### Ko-fi
- Hilfe: neuer Abschnitt "Unterstuetzen" mit Link zu Ko-fi (freiwillig, das Add-on bleibt kostenlos)

## [2.10.0] - 2026-09-26
### Rechnungsimport fuer Charge myHyundai (DCS)
- Rechnungsimport erkennt Rechnungen von Digital Charging Solutions (Charge myHyundai u.a.): jeder Ladevorgang aus der "Uebersicht der Ladevorgaenge" wird einzeln uebernommen, auch bei mehreren Laenderrechnungen in einer PDF
- Die Nettopreise der Uebersicht werden mit der MwSt. der jeweiligen Laenderrechnung (z.B. AT 20 %, DE 19 %) auf brutto umgerechnet; abgebrochene Vorgaenge mit 0 kWh fallen weg
- Eine "Kostenuebernahme durch Dritte" wird anteilig auf die Ladevorgaenge derselben Rechnung verteilt und in der Notiz vermerkt
- Behoben: solche Rechnungen wurden bisher als EnBW mit pauschal 49 ct/kWh und falsch zugeordneten Daten eingelesen

## [2.9.0] - 2026-09-25
### Heimladungen einzeln aus Home Assistant
- Home Assistant kann jede Ladung zuhause am Ladeende schicken (POST /api/ladung): Datum, Uhrzeit, kWh aus Netz und PV und optional die Kosten – in der Liste stehen Heimladungen dann einzeln statt nur als Monatssumme
- Einstellungen → "Ladungen aus Home Assistant empfangen": Token erzeugen, Adresse und Token zum Kopieren; ohne Token ist der Empfang aus
- Neue Vorlage vorlagen/homeassistant/ev_ladung_senden.yaml: merkt sich beim Ladebeginn die Zaehlerstaende, schickt am Ende die Differenzen, teilt eine Ladung am Monatswechsel und meldet Fehler als Benachrichtigung in HA
- Nichts doppelt, nichts verloren: der naechtliche Abruf und der Zeitraum-Import legen nur noch den Rest (Zaehlerwert minus Einzelladungen) als Monatssumme an; eine Ladung, die nicht ankam, steckt im Rest
- Dieselbe Ladung darf mehrfach ankommen (Kennung: Ladebeginn); Einzelladungen ohne Kosten werden mit dem Stromtarif ihres Tages bewertet und bei einem Tarifwechsel neu bewertet

## [2.8.1] - 2026-09-25
### Galerie eingeklappt
- Einstellungen → Fahrzeugbild: die Galerie ist eingeklappt und oeffnet sich per Klick auf "Aus der Galerie wählen" – die 30 Bilder machen die Seite nicht mehr voll; das gewaehlte Bild steht weiter darueber

## [2.8.0] - 2026-09-25
### Dynamischer Stromtarif: tatsaechliche Kosten fuer Netz ins Auto
- Neuer optionaler Sensor "Kosten Netz ins Auto (€)": ein fortlaufender Kostenzaehler aus HA. Der Import bewertet die Netz-Monatssumme dann mit Kosten ÷ kWh statt mit dem Stromtarif – passend fuer Tibber, aWATTar, Octopus & Co.
- Neue Vorlage vorlagen/homeassistant/ev_netzkosten.yaml: addiert zu jeder kWh aus dem Netz den Preis in diesem Moment (€/kWh, ct/kWh oder €/MWh wird erkannt; Aufschlag und MwSt. fuer reine Boersenpreise einstellbar); funktioniert mit dem HA-Paket, dem Node-RED-Flow und eigenen Zaehlern
- Solche Monate tragen die Notiz "dynamischer Tarif" und bleiben beim Anlegen oder Loeschen eines Stromtarifs unveraendert. Fehlt der Kostenwert oder ist der Preis unplausibel (ueber 150 ct/kWh), gilt wie bisher der Stromtarif – das Importprotokoll nennt den Grund
- HA-Import: Spalte "Netz €" in der Vorschau, sobald ein Kostenzaehler eingetragen ist; InfluxDB: Measurement "EUR" einstellbar
- Einrichtung: Kostenzaehler bei Schritt 3 (Sensoren) und Hinweis zum dynamischen Tarif bei Schritt 5 (Stromtarif) erklaert
- Hilfe: Abschnitt Dynamischer Stromtarif; der Hinweis zur Neubewertung der importierten Monatssummen beim Tarifwechsel ist korrigiert

## [2.7.1] - 2026-09-25
### Galerie: VW ID.3, ID.4, ID.7 und ID. Buzz
- Vier weitere Fahrzeugbilder in der Galerie (VW ID.3, ID.4, ID.7, ID. Buzz) – jetzt 30 Bilder

## [2.7.0] - 2026-09-25
### Galerie der Fahrzeugbilder
- Einstellungen → Fahrzeugbild: Galerie der mitgelieferten Bilder, ein Klick uebernimmt das Bild; Vorschaubilder werden verkleinert (etwa 8 KB statt 400 KB)
- Urheber, Vorlage und Lizenz (aus fahrzeugbilder/CREDITS.md) stehen unter dem gewaehlten Bild und als Tooltip im Dashboard
- Neue Bilder erscheinen ohne Code-Aenderung: Datei in fahrzeugbilder/, Name in der README-Tabelle, Nachweis in CREDITS.md
- Das Add-on liefert den Ordner fahrzeugbilder/ mit (ohne den Arbeitsordner final/)
- Behoben: nach einem Bildwechsel zeigte das Dashboard mitunter noch das alte Bild aus dem Browser-Cache

## [2.6.0] - 2026-09-25
### Simulationsmodus: Ersparnis testen, bevor man ein E-Auto kauft
- Einstellungen → Simulationsmodus: aus den echten km des jetzigen Autos und dem echten Kraftstoffpreis rechnet die App, was ein E-Auto gekostet haette – km ÷ 100 × EV Referenz × (1 + Ladeverluste), aufgeteilt nach einstellbaren Anteilen PV, Netz (Stromtarif des Monats) und oeffentlich (ct/kWh)
- Nichts wird gespeichert: Dashboard, Statistik, Diagramme und Mail-Bericht rechnen live mit den simulierten Ladungen; oben auf jeder Seite steht ein Hinweis, der Bericht traegt "(Simulation)" im Titel
- Nach dem Kauf: Simulation aus – die Statistik zeigt zusaetzlich "Prognose gegen tatsaechlich" fuer dieselben km
- Einrichtung: Hinweis fuer alle ohne E-Auto; die Sensoren PV/Netz ins Auto gelten dann als optional
- Hilfe: neuer Abschnitt Simulationsmodus

## [2.5.4] - 2026-09-25
### InfluxDB 3 Core: Abfragen in Zeitfenstern
- InfluxDB 3 Core liest je Abfrage nur begrenzt viele Parquet-Dateien (Standard 432, etwa 72 Stunden). Die App fragt deshalb in Fenstern von hoechstens 48 Stunden ab und setzt sie zusammen; meldet die Datenbank die Grenze trotzdem, wird das Fenster halbiert. Vorher: "Query would scan 5000 Parquet files, exceeding the file limit"
- Sensorsuche und Tabellenwahl schauen nur in die letzten zwei Tage; die Suche zeigt "zuletzt MM/JJJJ" statt des ganzen Datenzeitraums
- Reicht selbst ein Fenster von einer Stunde nicht, erklaert die Meldung, wie man die Grenze in InfluxDB anhebt (--query-file-limit bzw. INFLUXDB3_QUERY_FILE_LIMIT)

## [2.5.3] - 2026-09-25
### InfluxDB 3.x: Sensor wird ueber den Friendly Name gefunden
- InfluxDB 3.x: das Measurement (die Tabelle) eines Sensors muss nicht mehr stimmen – steht der Name nicht im eingestellten Measurement (z.B. "EUR/L", der Sensor liegt aber unter "€"), sucht die App ihn in den uebrigen Measurements. Vorher: "table 'public.iox.EUR/L' not found"
- Steht der Name in keinem Measurement, nennt die Meldung die vorhandenen Measurements

## [2.5.2] - 2026-09-25
### Lesbare Links
- Textlinks in der ganzen App in Hellblau statt im Standard-Blau/-Lila des Browsers, das auf dem dunklen Hintergrund kaum lesbar war (Kontrast 5,9 : 1 statt 1,8 : 1); Knoepfe und Tabs unveraendert

## [2.5.1] - 2026-09-25
### Fahrzeugbilder: Ordner und Prompt fuer Bild-KIs
- Neuer Ordner fahrzeugbilder/ im Repo mit fertigen Bildern (zunaechst Kia EV3 Orange) und einer Anleitung: Vorgaben (16:9, transparenter oder einfarbiger Hintergrund #14171E, Dreiviertelansicht) und Prompts fuer ChatGPT, Gemini & Co. – aus dem eigenen Foto oder neu erzeugt
- Einrichtung, Einstellungen → Fahrzeugbild, Hilfe und README verlinken darauf
- Datenquellen-Auswahl ohne den Zusatz "– neu"

## [2.5.0] - 2026-09-25
### InfluxDB 3.x als Datenquelle
- Neue Datenquelle InfluxDB 3.x (Core/Enterprise): Verbindung ueber URL, Datenbank und Token, abgefragt per SQL (/api/v3/query_sql) – Flux gibt es in InfluxDB 3 nicht mehr
- Datenbanksuche, Verbindungstest, Import, Stunden fuer Akkuverbrauch und Ladeerkennung wie bei InfluxDB 1.x/2.x; Tag und Measurements aus dem Bereich "Erweitert" gelten auch hier
- Klartext bei abgelehntem Token (mit den letzten vier Zeichen) und unbekannter Datenbank
- Hilfe, Einrichtung und README nennen InfluxDB 3.x

## [2.4.1] - 2026-09-25
### Verstaendliche Fehlermeldungen bei InfluxDB 2.x
- InfluxDB 2.x: bei HTTP 401 nennt die App die Ursache – das Token wird nicht angenommen – mit den letzten vier Zeichen des gespeicherten Tokens zum Abgleich und dem Hinweis, dass bei mehreren InfluxDB-Instanzen jede eigene Tokens hat
- Ebenso bei unbekannter Organisation oder nicht lesbarem Bucket; gilt fuer Verbindungstest, Datenbanksuche und Import, die Rohmeldung der Datenbank steht weiter dahinter

## [2.4.0] - 2026-09-25
### Einrichtung: Schnellstart mit Stand je Schritt
- Neue Seite Hilfe → Einrichtung: zehn Schritte von Fahrzeug und Vergleich ueber Verbindung, Sensoren, Datenbank, Stromtarif und Import bis Bericht und Backup – mit Link zur jeweiligen Seite
- Bei jedem Schritt steht, ob er erledigt ist (z.B. Stromtarif fehlt, 12 Monate mit km); Sensoren, in denen noch der Beispielwert der Erstinstallation steht, sind als "pruefen" markiert
- Verbindungstest direkt auf der Seite
- Einstellungen: Verbindungstest und Datenbanksuche melden ungespeicherte Verbindungsdaten, statt mit den alten Werten zu scheitern – erst speichern, dann testen
- Hilfe und README: Schnellstart verweist auf die Einrichtung

## [2.3.2] - 2026-09-25
### InfluxDB-Measurements eingeklappt, Hinweis auf kWh
- Einstellungen: der Abschnitt "InfluxDB – Sensor finden" ist jetzt ein zugeklappter Bereich "Erweitert: InfluxDB-Measurements" – die Sensorsuche fuellt ihn beim Uebernehmen aus; die Werte bleiben wirksam
- Sensoren: Hinweis, kWh-Zaehler in kWh anzulegen, nicht in Wh (die App rechnet nicht um)
- Sensorsuche: Warnung, wenn fuer PV oder Netz ins Auto ein Treffer in Wh uebernommen wird

## [2.3.1] - 2026-09-25
### Autogas als Vergleichsfahrzeug
- Einstellungen → "Vergleich mit": neben Benziner und Diesel jetzt auch Autogas-Auto (LPG)
- Standard-CO2-Faktor fuer Autogas 1,64 kg/L; Beschriftungen wie "Autogaspreise" und "Ersparnis vs. Autogas-Auto"
- Tankerkoenig liefert keine Autogaspreise – den LPG-Preis je Monat von Hand eintragen oder einen eigenen Sensor verwenden

## [2.3.0] - 2026-09-25
### Vergleich mit einem Diesel statt einem Benziner
- Einstellungen → Berechnungsparameter: neues Feld "Vergleich mit" – Benziner oder Diesel
- Mit Diesel heissen Menue, Seiten, Diagramme, Statistik, Mailbericht und Hilfe entsprechend (Dieselpreise, Diesel-Kosten, Ersparnis vs. Diesel …); gerechnet wird wie bisher Liter × Preis des Monats
- CO2-Faktor: beim Wechsel springt der Standardwert mit um (Benzin 2,37, Diesel 2,65 kg/L); ein selbst eingetragener Wert bleibt stehen
- Vorhandene Preise und Sensoren bleiben erhalten – fuer Diesel den Dieselpreis-Sensor (z.B. Tankerkoenig) eintragen

## [2.2.1] - 2026-09-25
### Farben bei Veraenderungen, Anleitung fuer den Node-RED-Import
- Statistik: Anteil Netzbezug und Anteil oeffentlich werden jetzt gewertet – weniger ist besser (gruen), mehr schlechter (orange), wie bei Verbrauch und Kosten
- Monats- und Jahresbericht per Mail: die Veraenderung zur Vorperiode ist farbig – Stromkosten mit Minus gruen, Ersparnis und CO2 mit Plus gruen; km und kWh bleiben grau
- Mailbericht: Prozent der Veraenderung stimmt jetzt auch, wenn die Ersparnis der Vorperiode negativ war
- Benzinpreise: steigender Preis im selben Orange wie auf der Statistikseite
- Vorlagen: Schritt-fuer-Schritt-Anleitung zum Import des Node-RED-Flows (vorlagen/node-red/README.md); die .js-Quellen liegen jetzt in quellen/, damit nur die importierbare JSON-Datei im Ordner steht – eingefuegter .js-Code fuehrte zu "is not valid JSON"

## [2.2.0] - 2026-09-24
### Vorlagen: PV- und Netz-Anteil beim Laden selbst berechnen
- Neu im Repo unter vorlagen/: ein Node-RED-Flow und ein Home-Assistant-Paket, die die Ladeleistung der Wallbox in PV und Netz aufteilen und die Zaehler sensor.ev_ladung_pv / sensor.ev_ladung_netz anlegen – fuer "PV ins Auto" und "Netz ins Auto" im EV Tracker und fuers Energie-Dashboard
- Regel "Haus zuerst, das Auto bekommt den Ueberschuss": Netz ins Auto = min(Netzbezug, Wallbox-Leistung); ein Hausakku, der ins Auto entlaedt, zaehlt als PV (einstellbar). Es genuegen Netz- und Wallbox-Leistung, mit Energiezaehler der Wallbox wird dieser genau aufgeteilt
- Node-RED-Flow nur mit Standard-Knoten, im Node-RED-Add-on ohne Token; nur ein Einstellungs-Knoten auszufuellen, Einheiten W/kW und Wh/kWh werden erkannt
- Einstellungen und Hilfe verweisen auf die Vorlagen

## [2.1.4] - 2026-09-24
### Keine Mehrmonats-Strecke nach einer Datenluecke
- Import aus einer Datenbank: Liegt der letzte Kilometer- bzw. Zaehlerstand vor dem Monat mehr als 45 Tage zurueck, wird die Differenz nicht mehr uebernommen – sie waere die Strecke mehrerer Monate (z.B. 8.847 km fuer einen Monat nach einer Luecke). Stattdessen springt die HA-API ein; Vorschau und Protokoll nennen den Grund

## [2.1.3] - 2026-09-24
### Umbenannte Sensoren und Grund, wenn die Datenbank nichts liefert
- Mehrere Namen je Sensor mit "|" (z.B. "Alter Name | Neuer Name"): die Werte werden zusammengefuehrt, beim Kilometerstand stimmt auch der Monat der Umbenennung
- Import-Vorschau und Protokoll nennen den Grund, wenn die Datenbank fuer einen Wert nichts liefert (keine Werte im Monat, kein Vorwert, Fehlermeldung der Datenbank) – vorher sprang die App still auf Home Assistant um
- Datenbanksuche: "Uebernehmen" setzt bei InfluxDB auch das passende Measurement (z.B. "€" statt "EUR/L") und fragt, ob ein weiterer Name ergaenzt oder der vorhandene ersetzt werden soll

## [2.1.2] - 2026-09-24
### Import zeigt, woher jeder Wert kommt
- Zeitraum-Import: die Vorschau nennt die Quelle und markiert jeden Wert mit "DB" (aus der Datenbank) oder "HA" (Rueckfall auf Home Assistant)
- Importprotokoll: bei jedem Wert steht die Herkunft, z.B. "790 km (InfluxDB 1.x)" oder "2.151 €/L (HA-API)"; in der Vorschau geaenderte Werte als "von Hand"
- Importseite: veraltete Hinweise korrigiert (Stromtarif des Monats statt aktueller Tarif, naechtlicher Abruf auch aus der Datenbank)

## [2.1.1] - 2026-09-24
### Sensoren direkt in der Datenbank suchen
- Einstellungen: neuer Knopf "In Datenbank suchen" – findet Sensoren in der gewaehlten Datenbank (InfluxDB, PostgreSQL, Prometheus) samt Einheit und Zeitraum mit Daten; "Uebernehmen" traegt den Treffer in die passende Zeile ein
- PostgreSQL: Fehlermeldungen beim Verbindungstest verstaendlich (z.B. "Benutzer oder Passwort falsch", "Tabelle nicht gefunden – ist LTSS eingerichtet?")
- Alle Datenbank-Anbindungen gegen echte Server getestet (InfluxDB 1.8 und 2.7, TimescaleDB, VictoriaMetrics, Prometheus) – Testskript tests/datenquellen_docker_test.py

## [2.1.0] - 2026-09-24
### Weitere Datenbanken: InfluxDB 2.x, PostgreSQL/TimescaleDB, Prometheus
- Neben der HA-API und InfluxDB 1.x lassen sich jetzt auch InfluxDB 2.x (Flux, Token), PostgreSQL/TimescaleDB (HA-Integration LTSS) und Prometheus/VictoriaMetrics als Datenquelle waehlen – fuer Import, naechtlichen Abruf, Akkuverbrauch und Ladeerkennung; was die Datenbank nicht liefert, kommt weiter aus der HA-API. Die drei neuen Anbindungen sind als "neu" gekennzeichnet
- Einstellungen: je Datenquelle ein eigener Verbindungsblock mit Test-Knopf; die Spalte "Name in der InfluxDB" erscheint nur noch bei InfluxDB
- InfluxDB: der Tag, ueber den der Sensor gefunden wird, ist einstellbar (friendly_name oder entity_id); Monatsgrenzen jetzt in Ortszeit statt UTC
- Stundenwerte fuer den Akkuverbrauch beginnen jetzt mit der ersten Stunde des Zeitraums (vorher fehlte sie)

## [2.0.7] - 2026-09-24
### Korrekturen aus dem Funktionstest: Tarif je Monat, KFZ-Steuer, Ladeerkennung
- Verbrauch aus dem Akkustand und Ladeerkennung funktionieren jetzt auch im Add-on ohne eigenen HA-Token (nutzen wie der Import den Supervisor-Zugang)
- Importierter Netzbezug wird mit dem Stromtarif des jeweiligen Monats bewertet statt immer mit dem neuesten – bei einem Wechsel mitten im Monat tagesgenau gewichtet. Wird ein Tarif nachgetragen oder geloescht, werden die importierten Monate neu bewertet; bestehende Daten einmalig beim Start korrigiert
- Ladeerkennung: Heimladungen (aus HA nur als Monatssumme am 1.) gelten nicht mehr als "auswaerts geladen" – der Monatsbericht wartet dadurch nicht mehr grundlos bis zu 10 Tage
- KFZ-Steuer ist ein Jahresbetrag und wird jetzt auch im Gesamtzeitraum anteilig nach Monaten gerechnet (vorher nur einmal, egal wie viele Jahre erfasst sind)
- Zahleneingabe: "1.234,50" wird ueberall verstanden, bei km und Euro-Betraegen auch "1.234" als Tausenderpunkt (vorher 1,234 km bzw. stillschweigend verworfen)
- Benziner-Vergleich Monat fuer Monat mit dem Benzinpreis des jeweiligen Monats (Ø-Preis damit km-gewichtet) – Monatsdiagramm, Kachel und Jahresbericht ergeben jetzt dieselbe Summe; Monate ohne Benzinpreis erscheinen im Diagramm mit dem Ø-Preis
- Monatsbericht (Mail): "CO₂" wurde als "CO&sub2;" angezeigt, und die vier Kacheln standen untereinander statt zu zweit nebeneinander

## [2.0.6] - 2026-09-23
### Farbverlauf im Dashboard passt sich dem Fahrzeugbild an
- Farbverlauf und Fahrzeugname oben im Dashboard waren fest orange (passend zum Standardbild) – die Akzentfarbe wird jetzt aus dem hochgeladenen Fahrzeugbild ermittelt, bei Weiss/Silber/Schwarz ein neutraler Ton

## [2.0.5] - 2026-09-23
### Hinweistext zur Supervisor-Verbindung entfernt
- Der gruene Hinweis „Laeuft als Home-Assistant-Add-on ...“ auf der Einstellungen-Seite ist weg – die HA-URL/Token-Felder blenden sich weiterhin automatisch aus, wenn der Supervisor ohne manuelle Zugangsdaten verbindet

## [2.0.4] - 2026-09-23
### Groessenlimits fuer Uploads, CHANGELOG.md fuer den Add-on-Store
- PDF-Rechnungsupload auf 20 MB begrenzt, Einstellungen-Import auf 2 MB – vorher unbegrenzt, konnte theoretisch viel Speicher/Platz belegen
- CHANGELOG.md ergaenzt, damit der Update-Dialog im Home-Assistant-Add-on-Store die Aenderungen anzeigt statt „No changelog found“

## [2.0.3] - 2026-09-23
### Ueberfluessige HA-Felder im Add-on-Betrieb ausgeblendet
- HA-URL, HA-Token und „HA testen“ auf der Einstellungen-Seite verschwinden im Add-on-Betrieb, solange der Supervisor automatisch verbindet – Datenquelle-Auswahl und InfluxDB-Verbindung bleiben unveraendert sichtbar

## [2.0.2] - 2026-09-23
### Redirect-Fehler unter Ingress behoben
- Alle POST-Formulare mit mehrsegmentigem Pfad (z.B. /einstellungen/parameter, /steuer/thg/delete) leiteten unter Home-Assistant-Ingress auf eine doppelte, nicht existierende URL weiter ("Not Found") – jetzt korrekt aufgeloest

## [2.0.1] - 2026-09-23
### Home-Assistant-Add-on, Fahrzeugbild und -name einstellbar
- Läuft jetzt auch als Home-Assistant-Add-on (Ingress, automatische Supervisor-Anbindung ohne manuelles Access-Token) – zusätzlich zum bestehenden Standalone-Docker-Betrieb
- Fahrzeugbild im Dashboard per Upload in den Einstellungen austauschbar (JPG/PNG/WebP), mit Zurücksetzen aufs Standardbild
- Fahrzeugname in den Einstellungen frei wählbar statt fest „Kia EV3“ – erscheint im Dashboard-Kopf und als Vorschlag auf der Versicherungsseite
- Backup-Seite im Add-on-Betrieb an Home Assistants eigene Sicherungen angepasst; der bisherige Cronjob-Weg bleibt fuer den Standalone-Betrieb

## [2.0.0] - 2026-09-23
### Version 2.0: Instandhaltung, Versicherung und neue Menueleiste
- Neue Seite Instandhaltung: Werkstatt, Reifen, Verschleiss und HU je Rechnung erfassen, umgerechnet auf € pro 100 km – je Jahr und je Kategorie
- Neue Seite Versicherung: Gesellschaft, Deckung, SF-Klassen, Selbstbeteiligung, Jahreslaufleistung und Zusatzbausteine (Fahrerschutz, Werkstattbindung, Auslandsschutz, Schutzbrief) mit Verlauf je Fahrzeug
- Instandhaltung und Versicherung sind eigene Werte ohne Benziner-Vergleich und fliessen nicht in die Ersparnis auf dem Dashboard ein
- Warnung, wenn die gefahrenen km der letzten zwoelf Monate ueber der vereinbarten Jahreslaufleistung liegen
- Die Menueleiste ist zusammengefasst: Dashboard, Auswertung, Fahrten, Laden, Kosten, Verwaltung und Hilfe
- Beim Drueberfahren mit der Maus klappen die Unterseiten auf, z. B. unter Laden: Ladevorgaenge, Ladetarife, Stromtarif und Rechnungen
- Auf Handy und Tablet oeffnet der erste Tipp das Menue, der zweite die Seite

## [1.9.0] - 2026-09-22
### Ladetarife und Blockiergebühr
- Neue Seite Ladetarife: eigene Abos wie EnBW S/M/L mit ct/kWh AC/DC, Grundgebuehr, Blockiergebuehr, Fremdnetz-Preisen und Ladekarte erfassen
- Preisaenderungen als neuer Eintrag mit „gueltig ab“ – die Tabelle zeigt die Aenderung zum Vorgaenger, das Diagramm den Preisverlauf neben dem Heimstrompreis
- Tabelle „Was der Tarif wirklich kostet“: effektiver Preis je Monat inklusive Grundgebuehr
- Laden: neues Feld Blockiergebuehr (im Gesamtpreis enthalten), ct/kWh wird aus dem aktuellen Ladetarif des Anbieters vorbelegt

## [1.8.0] - 2026-09-22
### Ladeschwelle angeglichen, Monatswerte in der Statistik
- Der Verbrauch aus dem Akkustand trennt Fahrtabschnitte jetzt erst ab dem eingestellten „Mindestanstieg Ladung“ (Standard 5 Prozentpunkte) statt ab fest verdrahteten 0,5 – dieselbe Schwelle wie die Ladeerkennung
- Gemessen wird der Anstieg ab dem Tiefststand statt von Stunde zu Stunde: eine ueber Nacht schleichende AC-Ladung zaehlt als eine Ladung, und das Rauschen des Stundenmittels zerlegt einen Abschnitt nicht mehr in Ein-Prozent-Schnipsel
- Neue Tabelle auf der Statistikseite: Verbrauch aus dem Akkustand je Monat mit km, kWh und kWh/100 km fuer beide Zeitraeume und gewichteter Summenzeile
- Hinweis auf der Seite Berichte, dass „Ladung ab % Anstieg“ auch die Fahrtabschnitte steuert
- Das Stylesheet wird mit der Versionsnummer geladen – nach einem Update zeigt der Browser nicht mehr die alte Datei aus dem Cache

## [1.7.2] - 2026-09-22
### Messdaten zuruecksetzen
- Neu auf der Backup-Seite: „Messdaten zuruecksetzen“ – fuer den Fahrzeugwechsel oder um Testdaten zu entfernen
- Je Bereich waehlbar: gefahrene Kilometer, Ladevorgaenge, Benzinpreise, Akku-Abschnitte, THG-Eintraege; leere Bereiche sind gesperrt
- Der Knopf loescht nicht sofort, sondern klappt eine Rueckfrage mit der genauen Anzahl je Bereich auf – erst „Ja, endgueltig loeschen“ fuehrt es aus
- Einstellungen, Stromtarife, Lade-Anbieter und HA-Konfiguration bleiben erhalten; die Datenbank wird vorher als vor_reset_….db gesichert

## [1.7.1] - 2026-09-18
### Batteriestand auch aus InfluxDB
- Friendly Name fuer den Batteriestand in den Einstellungen, dazu das InfluxDB-Measurement fuer Prozentwerte (Standard „%“)
- Verbrauch aus dem Akkustand und Ladeerkennung lesen bei Datenquelle InfluxDB den Verlauf von dort; sonst oder als Rueckfall aus der HA-API
- Meldung nach dem Neuberechnen nennt die genutzte Quelle

## [1.7.0] - 2026-09-18
### Zeitraumauswahl und Statistikseite
- Zeitraumauswahl im Dashboard fuer alle Kennzahlen und Charts: gesamt, Jahre, Quartale des laufenden und letzten Jahres, Sommer (Apr–Sep) und Winter (Okt–Mär)
- Die gewaehlte Ansicht wird im Browser gemerkt
- KFZ-Steuer in Teilzeitraeumen anteilig nach Monaten
- Neue Seite Statistik: zwei Zeitraeume nebeneinander mit Differenz und Wertung, Schnellauswahl (Jahr gegen Vorjahr, Sommer gegen Winter …) und Monatsverlauf
- Stromtarif-Verlauf zeigt im Zeitraum den zu Beginn gueltigen Tarif
- Batteriestand-Sensor in den Einstellungen waehlbar
- Betraege im Dashboard mit Tausenderpunkt

## [1.6.0] - 2026-09-18
### Verbrauch aus dem Akkustand, Strommix
- Neues Ringdiagramm: Anteil der geladenen kWh aus PV, Netzbezug und oeffentlichem Laden
- Verbrauch aus dem Akkustand: Fahrtabschnitte zwischen zwei Ladungen, Akku-Abfall × 58,3 kWh ÷ gefahrene km – ohne Ladeverluste
- Verbrauchs-Chart zeigt beide Werte: laut Ladung und laut Akku
- Seite Fahrten: Liste der Fahrtabschnitte, Vergleich mit dem Verbrauch aus den Ladungen und Hinweis, wenn Ladevorgaenge zu fehlen scheinen
- Naechtlicher Abruf rechnet die letzten 45 Tage neu; die ganze Historie per Knopf
- Referenzlinie im Verbrauchs-Chart ist immer sichtbar
- Kennzahl-Kacheln auf anderen Seiten wieder richtig untereinander dargestellt

## [1.5.2] - 2026-09-17
### Schieberegler frueher sichtbar
- Der Zeitraum-Regler erscheint schon ab drei Monaten statt erst ab sechs

## [1.5.1] - 2026-09-17
### Bedienelemente und Feinschliff
- Schieberegler unter den Charts zum Eingrenzen des Zeitraums
- Umschalter Balken/Linie und Zuruecksetzen oben rechts im Chart
- Kennzahl-Kacheln mit Symbol in der jeweiligen Kennzahlfarbe
- Kopfzeile nur noch halb so hoch
- Gesamt-Ersparnis steht nur noch in der Kopfzeile, nicht mehr als Kachel

## [1.5.0] - 2026-09-17
### Neues Dashboard
- Kopfzeile im Dashboard mit Fahrzeugbild und der Gesamt-Ersparnis
- Charts auf Apache ECharts umgestellt: Farbverlaeufe, ruhigere Achsen, kompakte Legende und ein Tooltip mit allen Werten eines Monats
- Kraftstoffkosten-Vergleich als liegende Balken
- Benzinpreis-Chart beginnt nicht mehr bei 0 – Schwankungen sind wieder erkennbar
- Stromtarif-Verlauf reicht bis heute, da der letzte Tarif weiter gilt
- Datums- und Zahlenangaben in den Charts durchgaengig im deutschen Format
- Die Desktop-App (PyQt6) wurde entfernt; die Web-App loest sie vollstaendig ab

## [1.4.0] - 2026-09-14
### Handbuch und Importprotokoll
- Neue Seite „Hilfe“: Bedienung aller Seiten und Herleitung jeder Kennzahl
- Protokoll fuer den HA-Datenabruf auf der Seite „HA Import“ – je Monat gelesene Sensorwerte und uebernommene Werte mit Zeitstempel
- Der Zeitraum-Import wird ebenfalls protokolliert
- Versionsnummer und Aenderungslog in der App sichtbar

## [1.3.0] - 2026-08-27
### Naechtlicher Datenabruf
- Automatischer Abruf aus Home Assistant fuer laufenden Monat und Vormonat
- Ladevorgaenge nachtraeglich bearbeitbar
- Verbrauchsauswertung auf der Seite „Fahrten“ (kWh/100 km)
- Berichts-Zeitplan laeuft einmal taeglich statt stuendlich

## [1.2.0] - 2026-08-26
### Berichte per E-Mail
- Monats- und Jahresberichte mit Vergleich zur Vorperiode
- Automatischer Versand mit Vorschau und Einzelversand
- Monatsabschluss-Pruefung: Bericht wartet auf vollstaendige Daten
- Ladeerkennung ueber den Batterieverlauf – meldet fehlende Belege

## [1.1.0] - 2026-08-25
### Backup und Einstellungsverwaltung
- Taegliches Backup der Datenbank per rclone nach OneDrive
- Backup-Seite mit Status, Protokoll und Wiederherstellung
- Einstellungen als JSON-Datei sichern und laden
- Sensor-Konfiguration auf die tatsaechlich importierten Sensoren reduziert
- Fehlendes http:// in URLs wird automatisch ergaenzt
- Deutsches Zahlenformat in den Diagrammen

## [1.0.0] - 2026-08-04
### Erste Web-Version
- Web-Oberflaeche fuer Docker – loest die Desktop-App ab
- Dashboard, Fahrten, Laden, Benzin, Stromtarif, Steuer & THG
- Datenimport aus Home Assistant und InfluxDB
- Rechnungsimport aus PDF und Text
