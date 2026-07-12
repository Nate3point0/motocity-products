# 🚗 MotoCity Products

**Digital products, funnels, and lead magnets for the automotive audience — built with AI, sold on Systeme.io.**

Part of the [HULK ecosystem](https://github.com/Nate3point0) by [@Nate3point0](https://github.com/Nate3point0).

---

## What This Is

MotoCity is an automotive content and digital product brand. This repo contains the HTML, copy, and assets for MotoCity's funnel ecosystem — opt-in pages, thank-you pages, lead magnets, and product landing pages, all built as single-file HTML ready to deploy on Systeme.io.

Every page is AI-generated, human-refined, and battle-tested on live traffic.

---

## What's Inside

---

## Live Funnels

- 🔗 [MotoCity Hub](https://moto-city.systeme.io) — main brand page
- 📥 Car Buying Guide funnel
- 📥 Auto Insurance Secrets funnel
- 📥 First-Time Buyer Checklist funnel

---

## Tech Stack

- **Platform:** Systeme.io (Startup plan)
- **Pages:** Single-file HTML with embedded CSS/JS
- **Design:** CSS custom properties (brand tokens) — one change updates all pages
- **PDFs:** Generated via Python + WeasyPrint, styled to match brand
- **Email:** Systeme.io native sequences with TipTap HTML
- **AI:** Claude (copy) + ComfyUI (visuals) + HULK infrastructure (automation)

---

## How to Deploy a Page to Systeme.io

1. Open the `.html` file
2. Copy all content
3. In Systeme.io → Page Editor → add a **Raw HTML** block
4. Paste → Save → Publish

No build step. No dependencies. Paste and go.

---

## Design System

All pages share one set of brand tokens:

```css
--mc-primary: #E63946;      /* MotoCity red */
--mc-dark: #1A1A2E;         /* Deep navy background */
--mc-accent: #F4A261;       /* Warm orange accent */
--mc-text: #FFFFFF;
--mc-font: 'Inter', sans-serif;
```