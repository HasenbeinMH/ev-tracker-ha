# -*- coding: utf-8 -*-
"""
Test: Monatsuebertrag fuer "Verbrauch laut Wallbox/Ladesaeule".

Die erste Ladung eines Monats fuellt auf, was seit der vorigen Ladung gefahren wurde –
der Teil fuer die km im alten Monat zaehlt zum alten Monat. Geprueft werden die reine
Rechnung (berechnung.uebertraege), die Ausnahmen (Monatssumme, fehlende km je Tag),
Kennzahlen, Monatsbericht und die Wartebedingung fuer den Versand. Laeuft gegen eine
eigene Test-DB.

Aufruf (aus dem Repo-Ordner):
    python tests/uebertrag_test.py
"""
import os, sys, tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
TESTDIR = tempfile.mkdtemp(prefix="ev_uebertrag_")
os.environ["EV_TRACKER_DB"] = os.path.join(TESTDIR, "ev_tracker.db")
os.environ.pop("SUPERVISOR_TOKEN", None)
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "webapp"))

import database as db

ERG = []


def check(test, ok, detail=""):
    ERG.append((test, bool(ok), detail))


def nah(a, b, tol=1e-6):
    return a is not None and b is not None and abs(a - b) <= tol


NETZ = "Privat – Netzbezug"


def tage(von, bis, km):
    """km je Tag fuer alle Tage von..bis (inklusive)."""
    from datetime import date, timedelta
    t, ende, erg = date.fromisoformat(von), date.fromisoformat(bis), {}
    while t <= ende:
        erg[t.isoformat()] = km
        t += timedelta(days=1)
    return erg


db.init_db()
import berechnung, berichte, zeitraum
sys.path.insert(0, os.path.join(REPO, "webapp"))
import app as webapp

# ── Reine Rechnung: Beispiel aus der Hilfe ────────────────────────────────────
# Letzte Novemberladung am 25.11., 5 Tage zu 16 km (80 km) bis Monatsende,
# 3 Tage zu 13,33 km (40 km) bis zur Ladung am 03.12. mit 24 kWh -> 16 kWh zum November
km = {**tage("2026-11-01", "2026-11-30", 16.0), **tage("2026-12-01", "2026-12-03", 40 / 3)}
lade = [{"datum": "2026-11-10", "menge_kwh": 30.0, "anbieter": NETZ, "notiz": "HA-Ladung"},
        {"datum": "2026-11-25", "menge_kwh": 20.0, "anbieter": NETZ, "notiz": "HA-Ladung"},
        {"datum": "2026-12-03", "menge_kwh": 24.0, "anbieter": NETZ, "notiz": "HA-Ladung"}]
u = berechnung.uebertraege(lade, km)
check("November bekommt 16 kWh aus der Dezemberladung",
      nah(u["2026-11"]["rein"], 16.0) and u["2026-11"]["rein_datum"] == "2026-12-03", str(u))
check("Dezember gibt 16 kWh ab", nah(u["2026-12"]["raus"], 16.0) and nah(u["2026-12"]["kwh"], -16.0), str(u))
check("Summe aller Uebertraege ist null", nah(sum(e["kwh"] for e in u.values()), 0.0), str(u))

# Zwei Ladungen am selben Tag (PV- und Netzteil) zaehlen zusammen
lade2 = lade[:2] + [{"datum": "2026-12-03", "menge_kwh": 18.0, "anbieter": NETZ, "notiz": "HA-Ladung"},
                    {"datum": "2026-12-03", "menge_kwh": 6.0, "anbieter": "Privat – PV", "notiz": "HA-Ladung"}]
check("Teile einer Ladung am selben Tag zusammen",
      nah(berechnung.uebertraege(lade2, km)["2026-11"]["rein"], 16.0))

# Ein Monat ohne Ladung dazwischen: die Ladung verteilt sich nach km auf beide Vormonate
km3 = {**tage("2026-09-26", "2026-09-30", 10.0), **tage("2026-10-01", "2026-10-31", 10.0),
       **tage("2026-11-01", "2026-11-04", 10.0)}
lade3 = [{"datum": "2026-09-25", "menge_kwh": 10.0, "anbieter": "EnBW", "notiz": ""},
         {"datum": "2026-11-04", "menge_kwh": 80.0, "anbieter": "EnBW", "notiz": ""}]
u3 = berechnung.uebertraege(lade3, km3)
check("Ladung verteilt sich ueber einen ladefreien Monat",
      nah(u3["2026-09"]["rein"], 10.0) and nah(u3["2026-10"]["rein"], 62.0)
      and nah(u3["2026-11"]["raus"], 72.0), str(u3))

# Hochrechnung: nach der letzten Ladung (25.11.) noch 80 km bis Monatsende, Ø des Novembers
# = 50 kWh ÷ 400 km (01.–25.11.) = 12,5 kWh/100 km -> vorlaeufig 10 kWh
uh = berechnung.uebertraege(lade[:2], km)
check("Vorlaeufig hochgerechnet mit dem Ø des Monats",
      nah(uh["2026-11"]["rein"], 10.0) and uh["2026-11"]["vorlaeufig"]
      and nah(uh["2026-11"]["hoch_km"], 80.0) and nah(uh["2026-11"]["hoch_schnitt"], 12.5), str(uh))
check("Mit der ersten Ladung im neuen Monat nicht mehr vorlaeufig",
      not u["2026-11"]["vorlaeufig"], str(u))
km_kurz = {**tage("2026-11-01", "2026-11-30", 2.0)}
lade_kurz = [{"datum": "2026-10-01", "menge_kwh": 1.0, "anbieter": NETZ, "notiz": ""},
             {"datum": "2026-11-20", "menge_kwh": 10.0, "anbieter": NETZ, "notiz": ""}]
check("Zu wenige km fuer einen Ø: keine Hochrechnung",
      not berechnung.uebertraege(lade_kurz, km_kurz).get("2026-11", {}).get("vorlaeufig"))

# Ausnahmen
check("Ohne km je Tag kein Uebertrag", berechnung.uebertraege(lade, {}) == {})
luecke = {k: v for k, v in km.items() if k != "2026-11-28"}
check("Fehlt ein Tag, kein Uebertrag", berechnung.uebertraege(lade, luecke) == {})
mit_summe = lade + [{"datum": "2026-11-01", "menge_kwh": 99.0, "anbieter": NETZ,
                     "notiz": "Import 2026-11"}]
check("Monat mit Monatssumme bekommt keinen Uebertrag",
      "2026-11" not in berechnung.uebertraege(mit_summe, km))
mit_gebuehr = lade + [{"datum": "2026-12-01", "menge_kwh": 0, "gesamtpreis": 5.99,
                       "anbieter": "EnBW", "grundgebuehr": True}]
check("Grundgebuehr ist keine erste Ladung",
      nah(berechnung.uebertraege(mit_gebuehr, km)["2026-11"]["rein"], 16.0))

# ── Mit Datenbank: Kennzahlen, Bericht, Wartebedingung ───────────────────────
db.set_fahrt_monat("2026-10", 31 * 16.0)
db.set_fahrt_monat("2026-11", 30 * 16.0)
db.ersetze_fahrten_tag(None, {**tage("2026-10-01", "2026-10-31", 16.0),
                              **tage("2026-11-01", "2026-11-30", 16.0)})
db.add_ladevorgang("2026-10-20", 40.0, 30.0, 12.0, NETZ, 11, "AC", "")
db.add_ladevorgang("2026-11-10", 30.0, 30.0, 9.0, NETZ, 11, "AC", "")
db.add_ladevorgang("2026-11-25", 20.0, 30.0, 6.0, NETZ, 11, "AC", "")

check("Bericht wartet nicht auf die erste Ladung im Folgemonat",
      not any("Folgemonat" in o for o in webapp._monat_pruefen(2026, 11)["offen"]),
      str(webapp._monat_pruefen(2026, 11)["offen"]))
vorl = berichte._zeitraum_kennzahlen("2026-11-01", "2026-11-30", ["2026-11"])
# November vor der Dezemberladung: 15,71 kWh gehen an Oktober (30 × 11/21), Ø des Monats
# (50 − 15,71) ÷ 400 km, hochgerechnet auf 80 km nach der Ladung am 25.11.
raus = 30 * 11 / 21
hoch = (50 - raus) / 400 * 80
check("Monatsbericht vorlaeufig mit Hochrechnung",
      vorl["verbrauch_vorlaeufig"] and nah(vorl["verbrauch"], (50 - raus + hoch) / 480 * 100),
      f'{vorl["verbrauch"]} {vorl["verbrauch_vorlaeufig"]}')
check("Bericht kennzeichnet den vorlaeufigen Wert",
      "vorläufig" in berichte._uebertrag_text(vorl), berichte._uebertrag_text(vorl))
check("Oktober ist endgueltig",
      not berichte._zeitraum_kennzahlen("2026-10-01", "2026-10-31", ["2026-10"])["verbrauch_vorlaeufig"])

# Korrektur-Mail: Bericht ging vorlaeufig raus, dann kommt die erste Dezemberladung
import mailer
mails = []
mailer.sende_mail = lambda betreff, html, text="", cfg=None, **k: (mails.append((betreff, text)) or (True, "ok"))
import json
db.set_einstellung("mail_vorlaeufig", json.dumps({"monat": "2026-11", "verbrauch": vorl["verbrauch"]}))
webapp._korrektur_pruefen(db.get_mail_settings())
check("Ohne neue Ladung keine Korrektur", not mails and db.get_mail_settings()["mail_vorlaeufig"])

db.ersetze_fahrten_tag("2026-12-01", tage("2026-12-01", "2026-12-03", 40 / 3))
db.add_ladevorgang("2026-12-03", 24.0, 30.0, 7.2, NETZ, 11, "AC", "")
webapp._korrektur_pruefen(db.get_mail_settings())
check("Nach der ersten Ladung kommt die Korrektur-Mail",
      len(mails) == 1 and "Korrektur" in mails[0][0] and "endgültig" in mails[0][1], str(mails))
check("Merker danach geloescht", db.get_mail_settings()["mail_vorlaeufig"] == "")
webapp._korrektur_pruefen(db.get_mail_settings())
check("Korrektur nur einmal", len(mails) == 1)

kz = zeitraum.kennzahlen(zeitraum.aufloesen("2026-Q4"), zeitraum.laden())
d_nov = berichte._zeitraum_kennzahlen("2026-11-01", "2026-11-30", ["2026-11"])
check("Monatsbericht November: geladene kWh unveraendert", nah(d_nov["kwh"], 50.0), str(d_nov["kwh"]))
check("Monatsbericht November: Stromkosten beim Ladedatum", nah(d_nov["strom_kosten"], 15.0))
# November: 50 kWh geladen, 30 kWh der Ladung vom 10.11. gehoeren zu Oktober
# (Tage nach der Ladung: 21.–31.10. = 11 Tage, 01.–10.11. = 10 Tage: 30 × 11/21),
# 16 kWh aus der Dezemberladung kommen dazu
raus = 30 * 11 / 21
check("Monatsbericht November: Verbrauch mit Uebertrag",
      nah(d_nov["verbrauch"], (50 - raus + 16) / 480 * 100), str(d_nov["verbrauch"]))
check("Monatsbericht zeigt den Uebertrag", "Übertrag" in berichte._uebertrag_text(d_nov),
      berichte._uebertrag_text(d_nov))
fahrten = {m["monat"]: m for m in berechnung.verbrauch_pro_monat()}
check("Fahrten-Seite gleich Monatsbericht", nah(fahrten["2026-11"]["verbrauch"], d_nov["verbrauch"]),
      str(fahrten.get("2026-11")))
check("Fahrten-Seite zeigt geladene kWh", nah(fahrten["2026-11"]["kwh"], 50.0))
w = {x["monat"]: x for x in zeitraum.monatswerte(zeitraum.aufloesen("2026-Q4"), zeitraum.laden())}
check("Statistik-Monatswert gleich Monatsbericht", nah(w["2026-11"]["verbrauch"], d_nov["verbrauch"], 0.01),
      str(w["2026-11"]["verbrauch"]))
check("Quartal: Stromkosten unveraendert", nah(kz["strom_kosten"], 34.2), str(kz["strom_kosten"]))

# Simulation: kein Uebertrag
db.set_einstellung("simulation", "1")
check("Simulation ohne Uebertrag", berechnung.uebertrag_je_monat() == {})
db.set_einstellung("simulation", "0")

# ── Ausgabe ──────────────────────────────────────────────────────────────────
ok_n = sum(1 for e in ERG if e[1])
for test, ok, detail in ERG:
    if not ok:
        print(f"  FEHLER  {test}  {detail}")
print(f"\n{ok_n}/{len(ERG)} Pruefungen bestanden\n")
sys.exit(0 if ok_n == len(ERG) else 1)
