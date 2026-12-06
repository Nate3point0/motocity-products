#!/usr/bin/env python3
"""HULK Reseller Radar: sale-document normalizer + buy/pass calculator (stdlib only).

Usage:
  python3 -I radar.py normalize <firecrawl_scrape.json> [...] --today YYYY-MM-DD
  python3 -I radar.py calc --comps 115,159.99,165,65,44.65,115,86,120,80 \
      --percentile 33 --ship-charged 25 --label 25 --pack 5 --travel 5

Fee model (verify before each season): eBay "most categories" final value fee
13.6% of the total sale incl. shipping and buyer sales tax, plus $0.40/order
(>$10) or $0.30 (<=$10). Source: ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4822
"""
import argparse, json, re, resource, statistics, sys, time
from datetime import date

FVF_RATE = 0.136
TAX_UPLIFT = 1.08          # estimate: buyer sales tax is inside the fee base
MIN_PROFIT = 25.0          # floor per item, USD
MIN_ROI = 1.0              # 100% cash-on-cash
MIN_COMPS = 3              # fewer = low confidence, no max buy
MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def normalize(paths, today):
    seen, out = set(), []
    for p in paths:
        d = json.load(open(p))
        md, meta = d.get("markdown", ""), d.get("metadata", {})
        url = meta.get("sourceURL") or meta.get("url", "")
        m = re.search(r"/(\d{7})(?:/print)?$", url)
        sale_id = m.group(1) if m else url
        title = (re.search(r"^# (.+)$", md, re.M) or [None, ""])[1].strip()
        days = re.findall(r"###### (\w{3})\s+(\d{1,2})", md)
        dates = [date(today.year, MONTHS[mo], int(dd)) for mo, dd in days if mo in MONTHS]
        loc = re.search(r"([A-Z][A-Za-z .]+), CA (\d{5})", md)
        captions = [c for c in re.findall(r"!\[([^\]]{25,})\]", md)
                    if c != "Sale Picture"]
        rec = {
            "sale_id": sale_id, "url": url, "title": title,
            "city": loc.group(1).strip() if loc else None,
            "zip": loc.group(2) if loc else None,
            "dates": [x.isoformat() for x in dates],
            "item_evidence": captions[:60],
            "status": "ok",
        }
        if sale_id in seen:
            rec["status"] = "duplicate_suppressed"
        elif not dates:
            rec["status"] = "rejected_no_dates"
        elif max(dates) < today:
            rec["status"] = "rejected_stale"
        seen.add(sale_id)
        out.append(rec)
    return out


def calc(comps, pct, ship_charged, label, pack, travel):
    comps = sorted(comps)
    n = len(comps)
    if n < MIN_COMPS:
        return {"verdict": "FLAG", "reason": f"only {n} comps; need {MIN_COMPS}+",
                "max_buy": None}
    idx = max(0, min(n - 1, round(pct / 100 * (n - 1))))
    target = comps[idx]
    per_order = 0.40 if target > 10 else 0.30
    fee = FVF_RATE * (target + ship_charged) * TAX_UPLIFT + per_order
    net_before_buy = target + ship_charged - label - fee - pack - travel
    max_buy = min(net_before_buy - MIN_PROFIT, net_before_buy / (1 + MIN_ROI))
    res = {
        "comps_n": n, "median": round(statistics.median(comps), 2),
        "target_sale": target, "target_percentile": pct,
        "ebay_fee_est": round(fee, 2), "net_before_buy": round(net_before_buy, 2),
        "max_buy": round(max_buy, 2) if max_buy > 0 else 0.0,
    }
    if max_buy <= 0:
        res.update(verdict="PASS", reason=f"cannot clear ${MIN_PROFIT:.0f} profit and 100% ROI even at $0 buy")
    else:
        res.update(verdict="BUY_IF", reason=f"buy at or under ${max_buy:.0f}")
    return res


def main():
    t0 = time.perf_counter()
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("normalize"); n.add_argument("files", nargs="+")
    n.add_argument("--today", default=date.today().isoformat())
    c = sub.add_parser("calc"); c.add_argument("--comps", required=True)
    c.add_argument("--percentile", type=float, default=33)
    for k in ("ship-charged", "label", "pack", "travel"):
        c.add_argument(f"--{k}", type=float, default=0)
    a = ap.parse_args()
    if a.cmd == "normalize":
        result = normalize(a.files, date.fromisoformat(a.today))
    else:
        result = calc([float(x) for x in a.comps.split(",")], a.percentile,
                      a.ship_charged, a.label, a.pack, a.travel)
    json.dump(result, sys.stdout, indent=2)
    ru = resource.getrusage(resource.RUSAGE_SELF)
    print(f"\n# resources: wall {time.perf_counter()-t0:.3f}s, cpu {ru.ru_utime+ru.ru_stime:.3f}s, "
          f"maxRSS {ru.ru_maxrss/1024:.1f} MB", file=sys.stderr)


if __name__ == "__main__":
    main()
