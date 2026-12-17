
"""Recurring cash-flow automation: generate, total and deduplicate occurrences."""
import calendar
from collections import Counter, defaultdict
from datetime import date, timedelta

DEMO = {"reference": "2026-12-17", "months": 3, "rules": [
    {"label": "Client retainer", "kind": "in", "amount": 7500, "frequency": "monthly", "day": 10, "category": "revenue"},
    {"label": "Rent", "kind": "out", "amount": 2400, "frequency": "monthly", "day": 5, "category": "facilities"},
    {"label": "Payroll", "kind": "out", "amount": 9800, "frequency": "monthly", "day": 5, "category": "people"},
    {"label": "Software", "kind": "out", "amount": 320, "frequency": "monthly", "day": 15, "category": "tools"},
    {"label": "Market stock", "kind": "out", "amount": 450, "frequency": "weekly", "weekday": 1, "category": "suppliers"},
]}

def _add_months(d, k):
    y = d.year + (d.month - 1 + k) // 12
    m = (d.month - 1 + k) % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))

def analyze(data):
    if not isinstance(data, dict) or not data.get("rules"):
        raise ValueError("rules must be a non-empty list")
    ref = date.fromisoformat(data.get("reference", "2026-12-17"))
    months = int(data.get("months", 3))
    if months < 1 or months > 24:
        raise ValueError("months must be between 1 and 24")
    end = _add_months(ref, months)
    occurrences = []
    seen = Counter()
    for rule in data["rules"]:
        kind, amount = rule.get("kind"), float(rule.get("amount", -1))
        if kind not in ("in", "out") or amount < 0:
            raise ValueError("each rule needs kind in/out and amount >= 0")
        key = (rule.get("label", ""), kind, amount, rule.get("frequency"), rule.get("day"), rule.get("weekday"))
        seen[key] += 1
        dates = []
        if rule.get("frequency") == "monthly":
            day = int(rule.get("day", 1))
            if not 1 <= day <= 31:
                raise ValueError("day must be between 1 and 31")
            cur = date(ref.year, ref.month, min(day, calendar.monthrange(ref.year, ref.month)[1]))
            while cur < end:
                if cur >= ref:
                    dates.append(cur)
                cur = _add_months(date(cur.year, cur.month, 1), 1)
                cur = date(cur.year, cur.month, min(day, calendar.monthrange(cur.year, cur.month)[1]))
        elif rule.get("frequency") == "weekly":
            weekday = int(rule.get("weekday", 0))
            if not 0 <= weekday <= 6:
                raise ValueError("weekday must be between 0 and 6")
            cur = ref + timedelta(days=(weekday - ref.weekday()) % 7)
            while cur < end:
                dates.append(cur)
                cur += timedelta(days=7)
        else:
            raise ValueError("frequency must be monthly or weekly")
        for d in dates:
            occurrences.append({"date": d.isoformat(), "label": rule.get("label", ""),
                                "kind": kind, "amount": amount, "category": rule.get("category", "")})
    occurrences.sort(key=lambda o: (o["date"], o["label"]))
    inflow = sum(o["amount"] for o in occurrences if o["kind"] == "in")
    outflow = sum(o["amount"] for o in occurrences if o["kind"] == "out")
    by_month = defaultdict(float)
    for o in occurrences:
        by_month[o["date"][:7]] += o["amount"] if o["kind"] == "in" else -o["amount"]
    duplicates = [k[0] for k, c in seen.items() if c > 1]
    return {"occurrences": occurrences, "count": len(occurrences), "inflow": inflow,
            "outflow": outflow, "net": inflow - outflow,
            "by_month": dict(sorted(by_month.items())), "duplicates": duplicates}

def to_json(s):
    return {"agent": "ara1258",
            "metrics": [{"k": "occurrences", "v": s["count"]}, {"k": "inflow", "v": s["inflow"]},
                        {"k": "outflow", "v": s["outflow"]}, {"k": "net", "v": s["net"]}],
            "items": [{"t": o["label"], "v": o["amount"] if o["kind"] == "in" else -o["amount"],
                       "d": o["date"]} for o in s["occurrences"][:12]],
            "by_month": s["by_month"], "duplicates": s["duplicates"]}

def to_text(s):
    out = ("ARA 1258 - Cash Flow Assistant (demo, 2026-12-17)\n"
           f"{s['count']} occurrences · inflows {s['inflow']:.0f} · outflows {s['outflow']:.0f} · net {s['net']:.0f}\n")
    if s["duplicates"]:
        out += "duplicate rules flagged: " + ", ".join(s["duplicates"]) + "\n"
    for o in s["occurrences"][:12]:
        sign = "+" if o["kind"] == "in" else "-"
        out += f"- {o['date']} {o['label']} {sign}{o['amount']:.0f}\n"
    return out

def grafico_svg(s):
    months = list(s["by_month"].items()) or [("none", 0)]
    mx = max(1.0, max(abs(v) for _, v in months))
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 420" font-family="sans-serif">',
             '<rect width="900" height="420" fill="#18051c"/>',
             '<text x="40" y="48" font-size="28" fill="#ffffff">ARA 1258 - monthly net from recurring rules (demo)</text>']
    for i, (m, v) in enumerate(months):
        y = 90 + i * 64
        w = int(abs(v) / mx * 500)
        col = "#e879f9" if v >= 0 else "#f472b6"
        parts.append(f'<text x="40" y="{y+20}" font-size="18" fill="#c7d2e0">{m}</text>'
                     f'<rect x="170" y="{y}" width="{w}" height="30" rx="9" fill="{col}"/>'
                     f'<text x="{185+w}" y="{y+20}" font-size="17" fill="#ffffff">{v:+.0f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
