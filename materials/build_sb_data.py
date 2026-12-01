"""build_sb_data.py - generates assets/sb-data.js for the Caffeine and Light Bench.

CONSTRUCTED teaching data. Noor, her week, her drinks and her light are invented; the light
levels of each setting are ASSUMED illustrations, not measurements. The sourced parts are the
thresholds (Brown et al. 2022), the drink sizes (NHS; Gardiner et al. 2023), the half-life and its
range (Institute of Medicine 2001) and the 8.8 h coffee gap (Gardiner et al. 2023).

Run from the repo root:  python3 materials/build_sb_data.py
"""
import json, os

def hm(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)

# Drinks: mg of caffeine per serving.
DRINKS = {
    "coffee": {"name": "Coffee, 250 mL", "mg": 107, "src": "Gardiner et al. 2023 (standard serve)"},
    "instant": {"name": "Instant coffee, a cup", "mg": 100, "src": "NHS"},
    "tea": {"name": "Black or green tea, a cup", "mg": 75, "src": "NHS"},
    "cola": {"name": "Cola, a can", "mg": 40, "src": "NHS"},
    "energy": {"name": "Energy drink, 250 mL", "mg": 80, "src": "NHS"},
    "herbal": {"name": "Caffeine-free herbal tea", "mg": 0, "src": "no caffeine"},
}

# Light settings: melanopic EDI in lux at the eye. ASSUMED illustrations (see page).
LIGHT = {
    "out": {"name": "Outdoors in daylight", "edi": 1000},
    "dusk": {"name": "Outdoors, low evening sun", "edi": 300},
    "office": {"name": "Office desk, standard lighting", "edi": 150},
    "window": {"name": "Desk beside a window", "edi": 300},
    "homedesk": {"name": "Home desk, away from the window", "edi": 60},
    "transit": {"name": "Train or bus", "edi": 100},
    "ceiling": {"name": "Home, ceiling lights on", "edi": 50},
    "call": {"name": "Laptop call, room lights on", "edi": 60},
    "lamp": {"name": "Warm lamp only", "edi": 8},
    "street": {"name": "Bedroom, streetlight through thin curtains", "edi": 3},
    "dark": {"name": "Bedroom, blackout curtains", "edi": 0.5},
}

RULES = {
    "dayMin": 250,        # Brown 2022: daytime minimum melanopic EDI
    "eveMax": 10,         # Brown 2022: evening maximum, from 3 h before bed
    "nightMax": 1,        # Brown 2022: sleep environment maximum
    "eveHours": 3,
    "halfLifeDefault": 5,             # IOM 2001: mean about 5 h
    "halfLifeOptions": [1.5, 5, 9.5], # IOM 2001: range 1.5 to 9.5 h
    "coffeeGapHours": 8.8,            # Gardiner 2023
    "efsaDailyMg": 400,               # EFSA 2015
    "wake": hm("07:00"),
}

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
OFFICE = {"Mon", "Tue", "Thu"}
LATE = {"Tue", "Thu"}


def seg(a, b, kind):
    return [hm(a), hm(b), kind]


def office_day(late, r):
    """Light from wake to lights-out, then the night until the next 07:00 (+1440)."""
    lunch = "out" if r >= 3 else "office"
    s = [seg("07:00", "07:45", "ceiling"), seg("07:45", "08:00", "out"), seg("08:00", "08:30", "transit"),
         seg("08:30", "08:40", "out"), seg("08:40", "12:30", "office"), seg("12:30", "13:00", lunch),
         seg("13:00", "18:00", "office"), seg("18:00", "18:10", "dusk"), seg("18:10", "18:40", "transit"),
         seg("18:40", "18:50", "dusk")]
    out = hm("23:30") if late else hm("23:00")
    eve_start = out - 180
    home = "lamp" if r >= 4 else "ceiling"
    if late:
        # ceiling until the evening window, then home light; the 21:00 call cannot move
        s += [[hm("18:50"), eve_start, "ceiling"], [eve_start, hm("21:00"), home],
              seg("21:00", "22:00", "call"), [hm("22:00"), out, home]]
    else:
        s += [[hm("18:50"), eve_start, "ceiling"], [eve_start, out, home]]
    s.append([out, 1440 + 420, "dark" if r >= 4 else "street"])
    return s, out


def home_day(r):
    desk = "window" if r >= 3 else "homedesk"
    s = [seg("07:00", "07:45", "ceiling")]
    if r >= 3:
        s += [seg("07:45", "08:00", "out"), seg("08:00", "12:30", desk)]
    else:
        s += [seg("07:45", "12:30", desk)]
    s += [seg("12:30", "13:00", "out" if r >= 3 else "ceiling"), seg("13:00", "18:30", desk)]
    out = hm("23:00")
    eve_start = out - 180
    home = "lamp" if r >= 4 else "ceiling"
    s += [[hm("18:30"), eve_start, "ceiling"], [eve_start, out, home], [out, 1440 + 420, "dark" if r >= 4 else "street"]]
    return s, out


def drinks(day, r):
    if day in OFFICE:
        d = [["08:45", "coffee"], ["11:00", "coffee"], ["13:00" if r >= 2 else "15:30", "coffee"]]
        if day in LATE:
            d.append(["20:45", "herbal" if r >= 2 else "tea"])
    else:
        d = [["07:30", "coffee"], ["10:30", "coffee"], ["13:30" if r >= 2 else "16:00", "tea"]]
    return [[hm(t), k] for t, k in d]


RUNGS = [
    {"id": 1, "label": "Noor's usual week", "note": "Three coffees or teas a day, the last one mid-afternoon; tea before the late calls; ceiling lights all evening."},
    {"id": 2, "label": "Move the last cup", "note": "Same drinks, the afternoon cup moved to lunchtime; herbal tea before the late calls."},
    {"id": 3, "label": "Find the daylight", "note": "Rung 2, plus lunch outdoors every day, a morning walk and a desk by the window on home days."},
    {"id": 4, "label": "Dim the evening", "note": "Rung 3, plus warm lamps for the last 3 hours and blackout curtains. The 21:00 call stays."},
]


# Noor's 7-night sleep diary (constructed), in the Consensus Sleep Diary's core items:
# lights out, minutes to fall asleep, minutes awake in the night, final wake, out of bed.
DIARY = [
    {"night": "Mon", "lightsOut": "23:05", "sol": 25, "waso": 10, "wake": "06:50", "up": "07:05"},
    {"night": "Tue", "lightsOut": "23:40", "sol": 45, "waso": 20, "wake": "06:55", "up": "07:05"},
    {"night": "Wed", "lightsOut": "23:00", "sol": 20, "waso": 10, "wake": "06:55", "up": "07:10"},
    {"night": "Thu", "lightsOut": "23:35", "sol": 40, "waso": 25, "wake": "06:50", "up": "07:05"},
    {"night": "Fri", "lightsOut": "00:30", "sol": 15, "waso": 15, "wake": "08:40", "up": "09:10"},
    {"night": "Sat", "lightsOut": "00:15", "sol": 15, "waso": 10, "wake": "08:30", "up": "09:00"},
    {"night": "Sun", "lightsOut": "23:20", "sol": 35, "waso": 15, "wake": "06:50", "up": "07:00"},
]


def build():
    rungs = []
    for r in RUNGS:
        days = []
        for i, d in enumerate(DAYS):
            light, out = (office_day(d in LATE, r["id"]) if d in OFFICE else home_day(r["id"]))
            days.append({"day": d, "office": d in OFFICE, "late": d in LATE, "lightsOut": out,
                         "light": light, "drinks": drinks(d, r["id"])})
        rr = dict(r)
        rr["days"] = days
        rungs.append(rr)
    return {"drinks": DRINKS, "light": LIGHT, "rules": RULES, "rungs": rungs, "diary": DIARY,
            "antiLever": {"label": "One more 4 pm coffee", "time": hm("16:00"), "kind": "coffee"}}


if __name__ == "__main__":
    data = build()
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "assets", "sb-data.js")
    with open(out, "w") as f:
        f.write("/* sb-data.js - GENERATED by materials/build_sb_data.py. Constructed teaching data; do not edit by hand. */\n")
        f.write("(function (r) { var D = " + json.dumps(data, separators=(",", ":")) +
                "; if (typeof module === \"object\" && module.exports) module.exports = D; else r.SB_DATA = D; })(this);\n")
    print("wrote", os.path.relpath(out), len(json.dumps(data)), "bytes")
