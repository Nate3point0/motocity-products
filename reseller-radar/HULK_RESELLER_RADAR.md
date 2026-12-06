# HULK Reseller Radar — WO-HULK-RESELLER-RADAR-001

**Status:** first document-to-profit test run 2026-12-06 (Sun, ~12:10 AM PT). Read-only. Nothing bought, listed, installed or messaged.
**Owner:** Nate (Ceepeezee) · eBay account `dailydealdepo`
**Scope of this milestone:** one working sale-to-profit alert. The 10-item daily Telegram report is the next milestone, not this one.

---

## 1. Result of the test (the alert)

> **ALERT — BUY IF ≤ $29 (offer $20–25) · confidence MEDIUM · sale ends TODAY Dec 6, 4 PM PT**
>
> **Item:** GAF Super 8 *sound* movie projector (exact model not visible in the listing caption)
> **Where:** "MASSIVE Estate Sale: Christmas Gifts, Collectibles & More", 223 Kennedy Rd, San Dimas CA 91773, Dec 4–6, 8 AM–4 PM. Cash or Venmo.
> **Source:** https://www.estatesales.net/CA/San-Dimas/91773/5177412 (listing photo caption: "…Coca-Cola glass bottles, Oreo Santa tin, GAF Super 8 sound movie projector, antique cast iron meat grinders")
> **On-site gate before paying:** model plate says 2000S / 3000S / 3100S (or another GAF sound model), it powers on, motor runs, lamp lights. If it will not power on → PASS (no parts-value comps were collected).
> **Why:** 9 dated sold comps in 90 days, median $115. Target sale is set conservatively at the 33rd percentile ($86).

| Line | Amount | Label |
|---|---|---|
| Target sale price | $86.00 | estimate (33rd pct of verified comps) |
| Shipping charged to buyer | $25.00 | estimate (comps averaged $19.69; heavy item) |
| Shipping label cost | −$25.00 | estimate, not quoted |
| eBay fee (13.6% × (sale + ship) × 1.08 tax uplift + $0.40) | −$16.70 | fee rate verified, tax uplift estimated |
| Packing | −$5.00 | estimate |
| Travel / prep | −$5.00 | estimate (sale is ~10 mi from Walnut) |
| **Net before purchase** | **$59.30** | estimate |
| **Maximum buy price** (keeps ≥ $25 profit and ≥ 100% ROI) | **$29** | rule output |
| Profit if bought at $25 | ≈ $34 | estimate |

**Unknowns that would change the call:** exact model, whether it runs, whether the estate company has already sold it (last day of the sale), and the real label cost for a ~15 lb box.

### Verified sold comps — eBay Seller Hub Product Research, Sold tab, last 90 days, ebay.com, pulled 2026-12-06 ~12:10 AM PT
Query: `GAF super 8 sound projector` (no condition filter). Summary panel: avg sold $87.69, range $6.99–$165, avg shipping $19.69, sell-through 14.08%, 10 sellers.

| Sold title (as listed) | Price | Ship charged | Date sold |
|---|---|---|---|
| Super 8 Sound / Silent Movie Projector GAF 3000 S TESTED WORKING Mint | $165.00 | $28.49 | Sep 26, 2026 |
| Vintage GAF 3000S Super 8 Sound Home Movie Projector Film | $159.99 | free | Sep 8, 2026 |
| GAF 2000 S Super 8 Sound Portable Movie Projector - Tested | $120.00 | $12.64 | Nov 16, 2026 |
| GAF 3100S Super 8 … Sound Projector 8mm Missing Bulb Untested | $115.00 | free | Sep 24, 2026 |
| Super 8 Sound/Silent Movie Projector GAF 3000 S TESTED WORKING | $115.00 | $30.73 | Oct 4, 2026 |
| GAF MODEL 3000S … FULLY TESTED (auction, 4 bids) | $86.00 | free | Oct 4, 2026 |
| GAF 3000 S Super 8 Sound & Silent Movie Projector – Working | $80.00 | $15.34 | Oct 23, 2026 |
| GAF 3100S Super 8 Sound Desktop Movie Projector w/ Manual | $65.00 | $19.98 | Oct 12, 2026 |
| GAF 3100S SOUND Adjustable Speed … (No Cables) VGC | $44.65 | $10.93 | Nov 7, 2026 |
| *(excluded: replacement drive belt, $6.99 — accessory, not the item)* | | | |

Sell-through is 14%, so expect this to sit for weeks. It is a December buy for a January sale, not a Christmas-week flip.

### Everything else the test evaluated (every recommendation has a reason)

| Sale / item | Verdict | Reason | Evidence |
|---|---|---|---|
| San Dimas 5177412 · Transformers 2-disc DVD, Optimus Prime transforming case | **PASS** | 32 comps, median $9.99, 46% sell-through. Net before buy $6.64, can never clear the $25 floor | Product Research, 90 days, pulled 2026-12-06 |
| San Dimas 5177412 · Smith Corona XD 5600 electronic typewriter | **FLAG → PASS** | 1 sale ($42.95 + $23.30 ship), 8.3% sell-through; below the 3-comp minimum | Product Research, 90 days (Used filter was on) |
| San Dimas 5177412 · Aloha Queen hula dancer dolls, NIB | **FLAG → PASS** | 1 sale ($19 + $12.45 ship), 12.5% sell-through | Product Research, 90 days (New filter was on) |
| San Dimas 5176662 (Pomelo, ends today 2 PM) · American Girl dolls | **FLAG** | Listing names no doll; a generic query returned accessories (5,662 sellers). Needs the doll's name on site before any max-buy can be set | https://www.estatesales.net/CA/San-Dimas/91773/5176662 |
| Walnut 5173902 / 5181930 · Walnut Tree Auction House "Important Asian Art" (Dec 10, Dec 17) | **PASS** | Lots described as "… Mark" (attributed, not authenticated); 26% buyer's premium + 3% card fee; authenticity risk is an eBay INAD risk | https://www.estatesales.net/CA/Walnut/91789/5173902 |
| West Covina 5158215, West Covina 5170368, Pomona 5170575 | **PASS (no evidence)** | No item-level text in the listing (photos only, or a ceramics museum fundraiser) | sale URLs in §4 |

---

## 2. Ingestion workflow (as run)

1. **Discover:** EstateSales.NET ZIP page `https://www.estatesales.net/CA/Rowland-Heights/91748` via Firecrawl (`formats: links`, `waitFor: 6000`). City pages without JS render return "0 Results", so the rendered links list is required. Sales inside the territory are sorted by distance.
2. **Fetch the sale document:** the `/print` view of each sale, via Firecrawl scrape → markdown. Direct `curl` from the cloud container is blocked by its egress proxy.
3. **Normalize:** `python3 -I radar.py normalize <scrape.json…> --today YYYY-MM-DD` → sale_id, URL, title, city, ZIP, dates, item evidence (photo captions). Rejects stale and undated sales, suppresses duplicate sale IDs.
4. **Pick candidates:** items with a brand plus model or product line in the text (captions or description).
5. **Comp:** Seller Hub → Research → Sold, last 90 days, ebay.com, in Nate's signed-in browser (Claude in Chrome). Read-only page view.
6. **Decide:** `python3 -I radar.py calc --comps … --percentile 33 --ship-charged … --label … --pack … --travel …` → BUY_IF / PASS / FLAG with a max buy price.
7. **Alert:** the block in §1. In the next milestone it goes to Telegram via hulk-relay.

## 3. Source permissions

| Source | Use | Allowed? |
|---|---|---|
| EstateSales.NET public sale pages | read sale text and photo captions | Public pages, read at low volume; no login used. For daily use, switch to the official **Treasure Tracker** email alerts as the trigger and keep the scrape to sales it flags |
| EstateSales.org | not used in this run | next milestone |
| eBay Seller Hub Product Research (Terapeak) | sold comps | Yes. eBay's own seller tool, in Nate's own signed-in session, read-only. No scraping of ebay.com search pages and no sold-data APIs are used |
| eBay Sell APIs (ebay-mcp) | listing drafts later | Only after a purchase, and only with approval |
| External repos (resell-agent, resell-helper, reseller-toolkit) | reference only | Not installed or copied. OmniList is not used (no license) |

## 4. Scoring formula

```
target_sale  = 33rd percentile of matched sold comps (90 days, same model and condition class)
ebay_fee     = 13.6% × (target_sale + ship_charged) × 1.08 + $0.40 (or $0.30 if ≤ $10)
net_before   = target_sale + ship_charged − label − ebay_fee − pack − travel
max_buy      = min(net_before − $25, net_before ÷ 2)      # $25 profit floor AND ≥ 100% ROI
verdict      = FLAG if comps < 3 or the product is not identified
               PASS if max_buy ≤ 0, or there is an authenticity / INAD risk
               BUY_IF ≤ max_buy otherwise
confidence   = HIGH: ≥ 10 comps, exact model known, testable on site
               MEDIUM: ≥ 5 comps, model family known
               LOW: anything else (never alert on LOW)
```
Fee rate verified 2026-12-06 at ebay.com/help (selling fees, id 4822): 13.6% most categories, on the total including shipping and sales tax, plus $0.30/$0.40 per order. The 1.08 tax uplift, label, pack and travel figures are estimates.

## 5. Ten-item shortlist format (next milestone)

```
#  | Verdict | Item | Sale (city, ends) | Max buy | Target sale | Est. profit | Comps (n, median, sell-through) | Confidence | Gate on site | Source URL
```
One line per item, sorted by estimated profit × confidence. Suppress any sale_id + item already alerted.

## 6. Inventory schema (record created only after a real purchase)

```
inventory_id, sale_id, source_url, item, model, purchase_date, buy_price, tax_paid,
comps_snapshot (n, median, pulled_at), max_buy_at_alert, condition_tested,
status (discovered|evaluated|purchased|prepared|listed|sold|delivered),
ebay_item_id, list_price, sold_price, ship_charged, label_cost, ebay_fees, net_profit
```

## 7. Test results and resource usage

| Check | Result |
|---|---|
| Source URL and evidence for every recommendation | ✓ (§1 tables) |
| No fabricated sold prices | ✓ every comp came from Product Research, with date |
| Fee and profit estimates marked | ✓ |
| Duplicate alerts suppressed | ✓ the same sale fed twice → `duplicate_suppressed` |
| Invalid or stale sale dates rejected | ✓ the San Dimas 5176662 doc run as of 2026-12-07 → `rejected_stale` |
| No marketplace authentication bypass | ✓ own session, own seller tool |
| No live listings or purchases | ✓ |
| Buy/pass reason on every item | ✓ |

**Resources measured (this run):**
- Firecrawl: 9 page scrapes = 9 credits (2 discovery pages + 7 sale documents). Sale documents were 29–73 KB of JSON each.
- Normalizer: 4 documents in 0.006 s wall, 0.026 s CPU, 14.9 MB peak RSS (cloud container, Python 3.13, stdlib only).
- Calculator: 0.003 s, about 14 MB peak RSS per run.
- Seller Hub Product Research: 6 queries, about 1–2 minutes of browser time in total.
- Installs: none.

**Gaps found:**
1. Product Research keeps a **condition filter** between queries without warning (Used on one query, New on another, none on others). The skill must reset filters, or state the condition, on every query.
2. One San Dimas listing (5176662) keeps its items in body text, not captions. The normalizer only captured 1 caption, so it should also extract named brands from the description.
3. Item-level evidence depends on the company writing captions. Photo-only sales (West Covina) need image reading, which this milestone did not do.

**MarkItDown verdict: do not adopt yet.** Every document in this test was an HTML page, which Firecrawl already converts to markdown, so MarkItDown would close no measured gap. Supacrawl already has PDF parsing (`services/pdf.py`, pdfplumber) for PDF auction catalogs. Revisit only if a real PDF or XLSX catalog fails with those tools.

## 8. Next actions

1. **Nate (today, before 4 PM PT):** if you're out sourcing, check the GAF projector at 223 Kennedy Rd, San Dimas. Pay $25 or less only if it powers on. Then tell Claude the buy price so the inventory record and listing draft can start.
2. **Claude (next session):** add description-text extraction and a filter-reset step, wire the alert to hulk-relay Telegram, then run the 10-item shortlist across all five cities.
