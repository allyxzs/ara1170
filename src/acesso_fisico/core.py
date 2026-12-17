"""Core of ARA 1170: physical-accessibility routine checklist.

Scores a home/day checklist across mobility, transfers, reach, breaks
and equipment, ranks practical priorities and builds a break schedule.
It is a planning companion only -- never a health assessment.
"""
CATEGORIES = ("mobility", "transfers", "reach", "breaks", "equipment")
POINTS = {"ok": 1.0, "attention": 0.5, "missing": 0.0}  # "na" is excluded
ACTIONS = {
    "mobility": "Clear and measure the route; remove loose obstacles and check lighting.",
    "transfers": "Check support points and seat height before the next transfer.",
    "reach": "Move daily items into the comfortable reach zone.",
    "breaks": "Set a gentle timer and plan a posture change or rest pause.",
    "equipment": "Inspect, charge or service the equipment and keep spares handy.",
}


def validate(items):
    if not items:
        raise ValueError("no items")
    for it in items:
        if not it.get("name"):
            raise ValueError("item without name")
        if it.get("category") not in CATEGORIES:
            raise ValueError(f"unknown category: {it.get('category')}")
        if it.get("status") not in (*POINTS, "na"):
            raise ValueError(f"unknown status: {it.get('status')}")
        w = it.get("weight", 1)
        if not isinstance(w, (int, float)) or not 1 <= w <= 3:
            raise ValueError(f"weight must be 1-3: {it['name']}")


def _grade(score):
    if score >= 85:
        return "strong"
    if score >= 65:
        return "steady"
    if score >= 40:
        return "attention"
    return "priority"


def break_plan(work_minutes=360, break_every_min=45, break_minutes=5, start="09:00"):
    if break_every_min <= 0 or work_minutes <= 0 or break_minutes <= 0:
        raise ValueError("break settings must be positive")
    h, m = (int(x) for x in start.split(":"))
    plan, t = [], break_every_min
    while t < work_minutes:
        total = h * 60 + m + t
        plan.append({"at": f"{total // 60 % 24:02d}:{total % 60:02d}",
                     "minutes": break_minutes, "after_min": t})
        t += break_every_min
    return plan


def evaluate(items, work_minutes=360, break_every_min=45, break_minutes=5):
    validate(items)
    scored = [it for it in items if it["status"] != "na"]
    if not scored:
        raise ValueError("all items are not applicable")
    total_w = sum(float(it.get("weight", 1)) for it in scored)
    earned = sum(POINTS[it["status"]] * float(it.get("weight", 1)) for it in scored)
    score = round(100 * earned / total_w, 1)
    by_category = {}
    for cat in CATEGORIES:
        group = [it for it in scored if it["category"] == cat]
        if not group:
            continue
        gw = sum(float(it.get("weight", 1)) for it in group)
        ge = sum(POINTS[it["status"]] * float(it.get("weight", 1)) for it in group)
        by_category[cat] = {
            "score": round(100 * ge / gw, 1),
            "ok": sum(1 for it in group if it["status"] == "ok"),
            "total": len(group),
        }
    severity = {"missing": 0, "attention": 1}
    pending = [it for it in scored if it["status"] != "ok"]
    pending.sort(key=lambda it: (severity[it["status"]],
                                 -float(it.get("weight", 1)), it["name"]))
    priorities = [{"id": it.get("id", ""), "name": it["name"],
                   "category": it["category"], "status": it["status"],
                   "weight": it.get("weight", 1),
                   "action": ACTIONS[it["category"]]} for it in pending]
    breaks = break_plan(work_minutes, break_every_min, break_minutes)
    return {
        "agent": "ara1170", "date": "2026-12-17", "score": score,
        "grade": _grade(score), "items": items, "count": len(items),
        "ok_count": sum(1 for it in scored if it["status"] == "ok"),
        "pending_count": len(pending), "by_category": by_category,
        "priorities": priorities, "breaks": breaks,
        "break_count": len(breaks), "break_every_min": break_every_min,
    }


def demo_items():
    rows = [
        ("clear_path", "Clear main route", "mobility", "ok", 3),
        ("doorway", "Doorway clear width", "mobility", "attention", 2),
        ("night_light", "Night lighting on route", "mobility", "ok", 1),
        ("grab_bars", "Grab bars checked", "transfers", "missing", 3),
        ("chair_height", "Chair height for transfers", "transfers", "attention", 2),
        ("transfer_aid", "Transfer aid within reach", "transfers", "ok", 2),
        ("daily_reach", "Daily items in reach zone", "reach", "ok", 2),
        ("kitchen_reach", "Kitchen items in reach zone", "reach", "attention", 2),
        ("break_timer", "Break timer set", "breaks", "ok", 2),
        ("posture_change", "Posture-change pauses planned", "breaks", "missing", 2),
        ("aid_check", "Mobility aid inspected", "equipment", "attention", 3),
        ("charger", "Charger and cables tidy", "equipment", "ok", 1),
        ("spares", "Spare parts and tools handy", "equipment", "missing", 1),
    ]
    return [{"id": i, "name": n, "category": c, "status": s, "weight": w}
            for i, n, c, s, w in rows]


def chart_svg(items):
    s = evaluate(items)
    cats = list(s["by_category"].items())
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Accessibility checklist score by category">',
           '<rect width="880" height="460" fill="#1a100b"/>',
           '<text x="40" y="48" font-family="monospace" font-size="24" font-weight="700" fill="#ffe9dc">ARA 1170 — Score by category (%)</text>']
    for i, (cat, v) in enumerate(cats):
        y = 92 + i * 68
        w = v["score"] / 100 * 560
        out.append(f'<text x="40" y="{y + 24}" font-family="monospace" font-size="16" fill="#f0c4a8">{cat}</text>')
        out.append(f'<rect x="190" y="{y}" width="560" height="34" rx="17" fill="#3a2418"/>')
        out.append(f'<rect x="190" y="{y}" width="{w:.1f}" height="34" rx="17" fill="#e08a5a"/>')
        out.append(f'<text x="766" y="{y + 24}" font-family="monospace" font-size="18" font-weight="700" fill="#ffe9dc">{v["score"]:.1f}</text>')
    out.append(f'<text x="40" y="438" font-family="monospace" font-size="16" fill="#ffb38a">overall {s["score"]:.1f} · {s["ok_count"]}/{s["count"]} ok · {s["pending_count"]} priorities</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
