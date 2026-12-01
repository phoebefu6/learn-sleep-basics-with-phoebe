"""local-gate.py - stand-in for course-estate-audit/gate.sh on the main Mac (gate.sh is work-Mac only).
Checks every courses/*.html and index.html: em/en dashes, tag balance, figure hexes against the
palette, SVG font sizes under 10.5px, meta phrases. Geometry (text overlap) is checked in the browser.
Usage: python3 materials/local-gate.py   (exit 1 on any defect)"""
import re, glob, os, sys
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ALLOWED = {h.upper() for h in "#65548C #453A63 #574878 #D2CBE4 #F5F2FA #211C2E #5E5770 #D4CEE0 #ECE8F3 #94560F #6E3F0A #FBF2E6 #FDFCFF #FFFFFF #991B1B #FEF2F2 #FCA5A5 #34D399 #FBBF24 #FB923C #F87171".split()}
bad = 0
files = sorted(glob.glob(os.path.join(root, "courses", "*.html"))) + [os.path.join(root, "index.html")]
for f in files:
    if not os.path.exists(f): continue
    t = open(f, encoding="utf-8").read(); name = os.path.relpath(f, root); issues = []
    for ch, nm in (("—", "em dash"), ("–", "en dash")):
        if ch in t: issues.append(nm + " x" + str(t.count(ch)))
    for tag in ("section", "details", "div", "figure", "svg", "summary", "g", "p", "ol", "table"):
        o = len(re.findall(r"<" + tag + r"[\s>]", t)); c = t.count("</" + tag + ">")
        if o != c: issues.append("tag %s open %d close %d" % (tag, o, c))
    for svg in re.findall(r"<svg[\s\S]*?</svg>", t):
        for h in set(re.findall(r"#[0-9A-Fa-f]{6}\b", svg)):
            if h.upper() not in ALLOWED: issues.append("off-palette " + h)
        for px in re.findall(r"font:\s*\d+\s+([\d.]+)px", svg):
            if float(px) < 10.5: issues.append("font %spx" % px)
    if "courses" in f:
        for ph in ("this course", "in this course", "the course teaches", "built with"):
            if re.search(ph, t, re.I): issues.append("meta: " + ph)
    for i in issues: print(name, "|", i)
    bad += len(issues)
print("local gate:", len(files), "files,", bad, "defects")
sys.exit(1 if bad else 0)
