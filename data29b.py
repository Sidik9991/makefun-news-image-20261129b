# data29b.py — story data for news-image-20261129 REFRESH (Sunday 29 November 2026)
# Written fresh in this session for the 20261129b rebuild. 50 stories, 13 regions,
# 19 fields, 15 pictured. Every number was verified against two independent
# sources (see RESEARCH.md) before drawing. Date discipline: only events that
# happened, or were first reported, on 29 Nov 2026 are stories; everything else
# is fenced into DATE CHECK below. The Spain lead now carries the VERIFIED
# RESULT (PP 132, Vox 52, PSOE 116; right bloc 186/350; Sanchez conceded),
# unlike the morning edition, which only had the vote and final polls.
# Regions: Europe, Middle East, East Asia, South Asia, SE Asia, Africa,
# North America, Central America, South America, Caribbean, Central Asia,
# Oceania, Global.

DATE_LINE = "SUNDAY 29 NOVEMBER 2026"
SUBHEAD = ("SPAIN'S RIGHT WINS 186 OF 350  ·  HORMUZ MINES HIT AGAIN  ·  "
           "PAKISTAN TROOPS TO SAUDI")

LEADS = [
    {
        "n": 1, "region": "Europe", "field": "Politics", "art": "ballot",
        "kicker": "SPAIN — SNAP ELECTION, RESULT IN",
        "headline": "Spain's right wins 186 of 350",
        "deck": "PP 132, Vox 52; Sánchez concedes after 8 years; "
                "turnout 79.5%.",
        "banner": "PP 132 · VOX 52 · RIGHT 186/350",
        "source": "Xinhua · Helsinki Times",
        "pin": (-3.7, 40.4),  # Madrid
    },
    {
        "n": 2, "region": "Middle East", "field": "War", "art": "tanker",
        "kicker": "STRAIT OF HORMUZ — DAY 18 OF WAR",
        "headline": "Two more tankers hit Hormuz mines",
        "deck": "IRGC: supertanker with 2m barrels struck; rial hits "
                "record 3m to the dollar.",
        "banner": "2 TANKERS MINED · RIAL 3,000,000/$",
        "source": "Xinhua · Anadolu",
        "pin": (56.3, 26.5),  # Strait of Hormuz
    },
    {
        "n": 3, "region": "Middle East", "field": "Defence", "art": "troops",
        "kicker": "PAKISTAN — TO SAUDI ARABIA",
        "headline": "Pakistan sends troops to defend Saudi",
        "deck": "First deployment under the Mecca pact as Houthi "
                "strikes on refineries go on.",
        "banner": "FIRST TROOPS UNDER MECCA PACT",
        "source": "AP · Al Jazeera",
        "pin": (46.7, 24.7),  # Riyadh
    },
]

PANELS = [
    {"n": 4, "region": "Middle East", "field": "Politics", "art": "handshake",
     "tag": "REPORTED",
     "headline": "Eisenkot ends unity talks, no deal",
     "line": "Netanyahu offered him first turn as PM; policy gaps "
             "too wide; deadline 6 Dec.",
     "source": "NPR · Euronews", "pin": (35.2, 31.8)},
    {"n": 5, "region": "Europe", "field": "War", "art": "drone",
     "tag": "REPORTED",
     "headline": "Russia hits substations in 5 regions",
     "line": "Overnight strikes kill 1 in Odesa; girl, 14, pulled "
             "alive in Zaporizhzhia.",
     "source": "h.ua · CBS", "pin": (35.2, 47.8)},
    {"n": 6, "region": "SE Asia", "field": "War", "art": "blast",
     "tag": "REPORTED",
     "headline": "Myanmar toll passes 70 in 2 days",
     "line": "AP: strikes hit wedding, market, school; 21 killed at "
             "wedding, 24 in Mrauk-U.",
     "source": "AP · AFP", "pin": (97.1, 19.9)},
    {"n": 7, "region": "Africa", "field": "Health", "art": "cross",
     "tag": "OFFICIAL",
     "headline": "Ebola deaths pass 6,000 in Congo",
     "line": "Worst outbreak on record; a newborn survives in a "
             "treatment centre.",
     "source": "Al Jazeera · Straits Times", "pin": (29.2, -1.7)},
    {"n": 8, "region": "Europe", "field": "Technology", "art": "hack",
     "tag": "OFFICIAL",
     "headline": "UK welfare systems still offline",
     "line": "DWP confirms deliberate cyberattack; portals down 48h+; "
             "payments continue.",
     "source": "AP · ITV", "pin": (-0.1, 51.5)},
    {"n": 9, "region": "North America", "field": "Culture", "art": "note",
     "tag": "OFFICIAL",
     "headline": "Beach Boys' Mike Love dies at 85",
     "line": "Co-founder died Sat night, announced Sun; hits include "
             "Good Vibrations.",
     "source": "AV Club · BBC", "pin": (-118.7, 34.0)},
    {"n": 10, "region": "Europe", "field": "Politics", "art": "vote",
     "tag": "OFFICIAL",
     "headline": "Swiss ease arms exports, 54.3% yes",
     "line": "Sales to 36 Western states allowed even at war; loud "
             "fireworks banned.",
     "source": "BBC · Le Monde", "pin": (7.4, 46.9)},
    {"n": 11, "region": "East Asia", "field": "Finance", "art": "coin",
     "tag": "REPORTED",
     "headline": "Binance hack blamed on N Korea",
     "line": "$6.3bn taken in minutes; World Liberty token fell over "
             "50%.",
     "source": "Yonhap · CNBC", "pin": (125.8, 39.0)},
    {"n": 12, "region": "Middle East", "field": "Energy", "art": "oil",
     "tag": "REPORTED",
     "headline": "OPEC+ to hold output; Brent $90.84",
     "line": "Brent down 21.2% in a month; stocks rally as oil "
             "slides.",
     "source": "Straits Times · The National", "pin": (16.4, 48.2)},
    {"n": 13, "region": "South Asia", "field": "Politics", "art": "march",
     "tag": "REPORTED",
     "headline": "2 dead in Bangladesh pre-vote clashes",
     "line": "Awami League and BNP supporters clash as Hasina says "
             "she will return.",
     "source": "SCMP · Al Jazeera", "pin": (90.4, 23.8)},
    {"n": 14, "region": "Europe", "field": "Migration", "art": "boat",
     "tag": "OFFICIAL",
     "headline": "Crete: 2,000 migrants by sea since Fri",
     "line": "Greece calls past 48 hours the hardest of the year; "
             "boats leave Libya.",
     "source": "France 24 · Inquisitr", "pin": (25.1, 35.3)},
    {"n": 15, "region": "Europe", "field": "Sport", "art": "ball",
     "tag": "OFFICIAL",
     "headline": "Derby drawn; Spurs win at Sunderland",
     "line": "Everton 1–1 Liverpool; Maddison x2, Spurs 2–0; "
             "Bournemouth win 11th.",
     "source": "AFP · BBC Sport", "pin": (-1.4, 54.9)},
]

# (headline, source, region, field) — one line each in the digest.
DIGEST = [
    ("US: 90+ aftershocks after LA quake", "ABC7 · AP",
     "North America", "Weather"),
    ("West Bank: settler assault, death-penalty bid", "France 24",
     "Middle East", "Law"),
    ("Taiwan final: DPP gains, KMT keeps Taipei", "BBC",
     "East Asia", "Politics"),
    ("China: reunification 'cannot be stopped'", "Al Jazeera",
     "East Asia", "Diplomacy"),
    ("Measles deaths hit historic low, WHO says", "Africanews",
     "Global", "Health"),
    ("Sudan: drones kill 14 civilians in W Kordofan", "The Hindu",
     "Africa", "War"),
    ("Balochistan: 11 coal miners abducted, killed", "BBC Urdu",
     "South Asia", "Crime"),
    ("Georgia: tens of thousands rally for EU path", "Tagesschau",
     "Europe", "Politics"),
    ("Yemen: gunmen hijack ship off Balhaf, leave", "AFP",
     "Middle East", "War"),
    ("Libya: Russian flotilla turns back after hit", "Africanews",
     "Africa", "War"),
    ("Honduras: bus crash kills at least 9, 28 hurt", "Reuters",
     "Central America", "Transport"),
    ("S Korea: rescue after ships collide off Incheon", "Yonhap",
     "East Asia", "Transport"),
    ("Indonesia: boy, 12, rescued from 30m borehole", "Al Jazeera",
     "SE Asia", "Society"),
    ("Japan: births rise for first time in 11 years", "Japan Times",
     "East Asia", "Society"),
    ("Laos leaves UN least-developed list", "SCMP",
     "SE Asia", "Development"),
    ("Palmeiras win Libertadores; Son scores twice", "FIFA",
     "South America", "Sport"),
    ("Russell takes Qatar GP pole; Antonelli 2nd", "Guardian",
     "Middle East", "Sport"),
    ("England win T20 series 3–1 in Australia", "BBC Sport",
     "Oceania", "Sport"),
    ("Márquez ends MotoGP career with 2nd place", "BBC Sport",
     "Europe", "Sport"),
    ("Shiffrin 2nd on Killington return", "CBC",
     "North America", "Sport"),
    ("UN rapporteur in Mexico, barred from Costa Rica", "BBC",
     "North America", "Diplomacy"),
    ("8 nations urge Palestinian vote in early 2027", "RFI",
     "Middle East", "Diplomacy"),
    ("Estonia to close Russia border as tensions rise", "Euronews",
     "Europe", "Politics"),
    ("Kamchatka hit by 6.7 quake, no tsunami", "USGS",
     "East Asia", "Science"),
    ("Black Friday online sales hit $13.1bn", "Adobe",
     "North America", "Markets"),
    ("Israel approves first Gaza stabilisation force", "Reuters",
     "Middle East", "Diplomacy"),
    ("Trump hails Sánchez loss as 'great news'", "WAtoday",
     "North America", "Politics"),
    ("Bundestag backs 2027 budget, €12bn for Ukraine", "Tagesschau",
     "Europe", "Politics"),
    ("Ukraine drones hit Tolyatti chemical plant", "Reuters",
     "Europe", "War"),
    ("US strikes ship defying Iran blockade", "AP",
     "Middle East", "War"),
    ("Saudi downs Houthi missile toward Riyadh", "AFP",
     "Middle East", "War"),
    ("Pakistan, India sign supplies agreement", "Reuters",
     "South Asia", "Diplomacy"),
    ("Bukele warns Haiti gangs to surrender", "Al Jazeera",
     "Caribbean", "Law"),
    ("Chess: Gukesh–Sindarov draw Game 4", "ANI",
     "Central Asia", "Sport"),
    ("Pirates hijack ship off Somalia", "Reuters",
     "Africa", "Crime"),
]

KPI = [
    ("79.5% TURNOUT", "SPAIN, FINAL"),
    ("186 SEATS", "RIGHT BLOC / 350"),
    ("3,000,000 RIALS", "PER DOLLAR"),
    ("$90.84 BRENT", "OIL, −21% / MO"),
    ("6,000+ DEAD", "EBOLA IN CONGO"),
    ("70+ KILLED", "MYANMAR STRIKES"),
]

TIMELINE = [
    ("01:15", "Kamchatka 6.7 quake"),
    ("10:54", "Russia hits 5 substations"),
    ("11:46", "Netanyahu–Eisenkot talk"),
    ("14:25", "Pakistan troops sent"),
    ("15:36", "Mike Love dies, 85"),
    ("19:00", "Spain polls close"),
    ("20:40", "Sánchez concedes"),
]

DATE_CHECK = [
    ("Duterte trial opens Mon 30 Nov", "Mon 30 Nov"),
    ("Victoria landslide", "Sat 28 Nov"),
    ("Kunar school blast, 10 killed", "Sat 28 Nov"),
    ("El Niño floods, 34 dead", "Sat 28 Nov"),
    ("LA quake 5.0, LAX windows shatter", "Sat 28 Nov"),
    ("Falklands tribunal 18–3", "Sat 28 Nov"),
    ("OpenAI sues Apple", "Sat 28 Nov"),
    ("MSF Gaza clinic strike", "Sat 28 Nov"),
    ("Lakenheath drones", "13 Nov; rep. 28 Nov"),
    ("DEA tip-line complaint", "Fri 27 Nov"),
    ("United Fidelity Bank shut", "Fri 27 Nov"),
    ("Bronson Reed dies, 38", "Fri 27 Nov"),
    ("Norse Atlantic bankrupt", "Fri 27 Nov"),
]

REGION_ORDER = ["Europe", "Middle East", "East Asia", "South Asia",
                "SE Asia", "Africa", "North America", "Central America",
                "South America", "Caribbean", "Central Asia", "Oceania",
                "Global"]


def stories():
    out = []
    for L in LEADS:
        out.append({"region": L["region"], "field": L["field"]})
    for p in PANELS:
        out.append({"region": p["region"], "field": p["field"]})
    for (_t, _s, r, f) in DIGEST:
        out.append({"region": r, "field": f})
    return out


def counts():
    from collections import Counter
    c = Counter(s["region"] for s in stories())
    f = Counter(s["field"] for s in stories())
    return ({r: c.get(r, 0) for r in REGION_ORDER}, dict(f))


def validate():
    assert len(LEADS) == 3, "need 3 leads"
    assert len(PANELS) == 12, "need 12 panels"
    assert len(DIGEST) == 35, "need 35 digest lines"
    assert len(LEADS) + len(PANELS) + len(DIGEST) == 50
    for L in LEADS:
        assert len(L["deck"]) <= 90, f"lead deck too long: {L['deck']}"
        assert len(L["banner"]) <= 40, f"banner too long: {L['banner']}"
        assert L["source"]
    for p in PANELS:
        assert len(p["headline"]) <= 48, f"panel headline too long: {p['headline']}"
        assert len(p["line"]) <= 90, f"panel line too long: {p['line']}"
        assert p["tag"] in ("CLAIM", "REPORTED", "OFFICIAL")
    for (t, s, r, _f) in DIGEST:
        assert len(t) <= 52, f"digest too long: {t}"
        assert s and r
    assert len(KPI) == 6
    assert len(TIMELINE) == 7
    pins = [s["pin"] for s in LEADS + PANELS]
    assert len(pins) == 15
    assert len({s["n"] for s in LEADS + PANELS}) == 15
    rc, fc = counts()
    assert sum(rc.values()) == 50
    assert len([r for r, v in rc.items() if v]) == 13, rc
    assert len(fc) == 19, fc
    return rc, fc


if __name__ == "__main__":
    print(validate())
