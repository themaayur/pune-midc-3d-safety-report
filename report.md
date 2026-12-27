# Industrial Safety & LOTO 3D Video Studio — Master Feasibility, Market & Technical Report

**Target Market:** Pune-Region MIDCs (Maharashtra, India) → Pan-India Online & Global Export  
**Concept:** Zero-Funding, Solo-Founder Hybrid Studio — Semi-Realistic CAD-Like 3D Safety Videos (`Photos → Gemini Structured JSON → Blender 4.5 EEVEE Next → EN / HI / MR MP4`)  
**Report Date / Data Access Date:** `2026-12-26 / 2026-12-27` (v2 Upgrade: Cycles OptiX RTX 3060 + Worker Story MP4 + MSME WTP & Combo Packages)  
**Color & Design Standard:** Dark Slate (`#0F172A`) · Brushed Steel (`#64748B`) · ISO Safety Amber (`#F59E0B`) · Hazard Red (`#DC2626`) · Teal (`#14B8A6`)

> **FX Reconciliation Note (Late December 2026):** Official **Financial Benchmarks India Pvt. Ltd. (FBIL)** reference rates published in December 2026 are **`1 USD = ₹92.8311`**, **`1 GBP = ₹118.5506`**, and **`1 EUR = ₹99.2074`** (24 Dec 2026), plus **`1 AED = ₹25.0874`** (17 Dec 2026) — used strictly for all market sizing and export arbitrage comparisons in Section 2 (`research/online_market_and_pricing.md`). API/TTS and unit-economics models (`research/gemini_blender_workflow.md`, `research/business_model_and_gtm.md`) use a conservative rounded late-December spot rate of **`1 USD = ₹93.00`** (spot range `₹92.85–₹93.20`; variance `+0.18%`, <₹0.17/USD).

> **Visual Labeling Standard:** Every graphic in this report is explicitly labeled as either an **AI Conceptual Illustration** (for strategy/editorial visualization) or an **Actual Blender 4.5.1 LTS EEVEE Next Render** generated directly on this workstation from `workflow/scripts/build_press_scene_bpy.py`, or a **Verified Data Diagram (SVG)**.

![Hero concept: Semi-realistic industrial 3D safety studio aesthetic — AI Conceptual Illustration](assets/images/hero_industrial_3d.jpg)
*Figure 0 — **AI Conceptual Illustration**: Target industrial-editorial aesthetic depicting a clean, semi-realistic H-frame press cell with ISO 3864/7010 hazard lighting (not a photographed client plant).*

---

## Executive Summary

| Key Metric | Verified Baseline / Calculated Figure | Evidence Type | Primary Source / Basis |
| :--- | :--- | :--- | :--- |
| **Registered factories — Pune District** | **6,404** (15.89% of Maharashtra's 40,299) | `Exact` | DISH Maharashtra (`mahadish.in`, June 2025 snapshot) |
| **Registered factory workers — Pune District** | **8,72,502** (25.47% of Maharashtra's 34,25,039) | `Exact` | DISH Maharashtra (`mahadish.in`, June 2025 snapshot) |
| **Major Accident Hazard (MAH) units — Pune** | **69** | `Exact` | DISH Maharashtra (`mahadish.in`, June 2025 snapshot) |
| **Maharashtra factory casualties (2020–2025)** | **1,040 deaths / 4,830 injured** *(~173.3 deaths/yr avg)* | `Exact` | MH Legislative Assembly reply (Dec 2026) |
| **OSH Code 2020 fatal-lapse minimum fine** | **₹5,00,000** *(20× legacy ₹25,000 minimum)* | `Exact` | OSH&WC Code Sec. 103 vs Factories Act Sec. 92 |
| **Pune mother tongue (Census 2011 C-16)** | **Marathi 78.17%** · **Hindi 10.04%** *(MH English: ~14.3%)* | `Exact` | Census of India 2011 (Tables C-16 & C-17) |
| **India Udyam/UAP MSMEs (Nov 30, 2026)** | **10.26 Cr** India · **1.27 Cr** Maharashtra | `Exact` | PIB / Ministry of MSME (`udyamregistration.gov.in`) |
| **India 3D Animation market growth** | **17.5% CAGR** *(USD 390.4M in 2023 → USD 1,185.7M by 2030)* | `Exact` | Grand View Research (broad 3D animation incl. VFX) |
| **Pure digital/API cost (90s, EN+HI+MR)** | **₹29.35** *(Lean Cycles)* / **₹130.78** *(Buf. 2× 720p Cycles)* | `Measured` | RTX 3060 OptiX + Gemini + TTS + MSEDCL `₹19.3024/kWh` |
| **Size-tiered combo packages (v2)** | **Pack S ₹12K** · **Pack M ₹48K** · **Pack L ₹1.45L** · **Single B ₹35K** | `Illustrative` | Pre-founder-labor; excl. 18% GST where applicable |
| **Fixed annual cash overhead (zero-funding)** | **₹7,061 – ₹13,061 / yr** | `Verified + Buffer` | Hostinger `.in` + Cloudflare Pages ₹0 + Udyam ₹0 |
| **Break-even order count (Pack M / Single B)** | **1 order** (cash overhead) · **~14 Pack M/yr** or **~19 B/yr** (₹50k/mo draw) | `Calculated` | Pack M CM `₹44,107.66` (`91.9%`) · B CM `₹32,569.22` (`93.1%`) |

### Strategic Verdict
1. **Acute local demand with enforceable urgency:** Pune district alone hosts **6,404 registered factories** and **8.72 lakh formal workers** (over a quarter of Maharashtra's registered factory workforce). With the **OSH&WC Code, 2020** in force nationally since **November 21, 2025** — raising the fatal-accident statutory minimum fine **20×** (from ₹25,000 to **₹5,00,000**) and lowering the Safety Officer threshold from 1,000 to **500 workers** (**250** for hazardous processes) — compliance-driven visual training budgets have a clear statutory catalyst.
2. **Real but narrower white space:** Marathi alone is **not** a moat — `TECH EHS`, `CORE-EHS`, `Santanu Productions`, `Synthesia`, and `HeyGen` already support Marathi. The defensible wedge combines **(a) semi-realistic CAD-like Blender 4.5 parametric 3D** (cleaner than AI meshes like Meshy/Tripo; vastly cheaper/faster than Unreal/Maya agencies; capable of pinch-point/LOTO physics that talking-head avatars cannot show), **(b) physical Pune MIDC site access**, **(c) transparent fixed MSME pricing**, and **(d) default EN/HI/MR deliverables**.
3. **Zero-funding viability:** Measured direct software, API, TTS, and RTX 3060 workstation electricity cost for a 90-second trilingual video is **₹29.35 (Lean Cycles hybrid-loop)** to **₹130.78 (Buffered 2× 720p Cycles, 2027 std rates + 3× retries)** — meaning **human engineering/EHS-QA hours, not compute**, are the bottleneck. Starting with **size-tiered DFY combo packages** (`Pack S ₹12K`, `Pack M ₹48K`, `Pack L ₹1.45L`) in Pune MIDCs funds kitbash asset reuse before launching an online photo-upload portal and export bundles (where US/UK/EU/UAE studios charge **4.0×–8.3×** India mid-tier CAD animation rates).

---

## 1. Pune-Region MIDCs, Regulation, Accidents & Workforce Languages

> Detailed primary file: [`research/pune_midc_and_regulation.md`](research/pune_midc_and_regulation.md)

![Pune-Region MIDC Industrial Corridors & Priority Zones — Verified Corridor Diagram](assets/images/pune_midc_corridor_map.svg)
*Figure 1 — **Verified Data Diagram (SVG)**: Schematic map of Pune-region MIDCs under RO Pune-I, RO Pune-II, RO Baramati, and the adjacent Satara spillover belt (Shirwal/Khandala), highlighting machinery/LOTO vs. chemical/reactor targeting priorities.*

### 1.1 District Baseline (DISH Maharashtra, 2025 Snapshot)

| Metric | Maharashtra | Pune District (Pune-1, Pune-2, Add. Pune) | Pune Share |
| :--- | ---: | ---: | ---: |
| **Registered Factories** | **40,299** *(2022: 37,972 · 2023: 38,720 · 2024: 39,680)* | **6,404** | **15.89%** |
| **Registered Factory Workers** | **34,25,039** *(31,01,225 M / 3,23,814 F)* | **8,72,502** | **25.47%** |
| **Major Accident Hazard (MAH) Units** | — | **69** | — |

### 1.2 Comprehensive Pune-Region MIDC & Industrial Belt Matrix

*(Strict tagging: **`[Proxy]`** = industry/real-estate directory estimate where MIDC publishes no official live tally; **`Not publicly reported`** = no official government figure accessible.)*

| Industrial Area / Estate | Taluka / District & Corridor | MIDC RO / Status | Verified Land Area | Major Sectors & Verified Anchor Firms | Unit / Employment Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bhosari / PCMC** | Haveli (PCMC), NH-60 & Old Mumbai–Pune Rd | RO Pune-I / City Div. (est. 1960s) | ~1,224 ha (~3,025 ac) `[Proxy — belt]` | Auto-ancillaries, forging, press shops, machine tools, plastics. *Tata Motors, Thermax, Force Motors, Century Enka.* | **Active units:** Not publicly reported (`[Proxy]`: **>4,000–4,500** units). **Emp:** Not publicly reported. |
| **Chakan (Ph I–V)** | Khed, Pune–Nashik NH-60 | RO Pune-I (5 phases) | ~2,700–3,000+ ha *(7k–10k+ ac incl. logistics)* | Auto OEMs, EV, heavy eng., packaging. *VW/Skoda, Mercedes, Mahindra, Bajaj, Tetra Pak, Gestamp, Bosch, ZF, Bridgestone.* | **Active units:** Not publicly reported (`[Proxy]`: **750+** units). Base rate ref: ~₹5,780–₹9,730/sq.m. |
| **Talegaon** | Maval, Mumbai–Pune Expwy | RO Pune-I (incl. Floriculture Park) | ~578–585 ha core *(broader corridors 5k–10k ac `[Proxy]`)* | Auto, construction eqpt., steel, logistics. *Hyundai, JCB, L&T, POSCO, Emerson, ESR/KSH parks.* | Not publicly reported. Base rate ref: ~₹4,730+/sq.m (industrial). |
| **Ranjangaon (5-Star)** | Shirur, NH-753F (~50–57 km NE) | RO Pune-II (5-Star; CETP) | ~925 ha (~2,285 ac) | White goods, electronics, auto, FMCG. *LG, Whirlpool, Stellantis/Fiat, Haier, Tata Steel, Carraro, 3M, ITC, Bekaert.* | **Active units:** Not publicly reported (`[Proxy]`: **500+** units). Base rate ref: ~₹3,110/sq.m. |
| **Kurkumbh (& Add.)** | Daund, NH-65 (~75–80 km E) | RO Baramati (Red/Orange chem.; KEPCSL CETP) | ~483 ha core | Bulk drugs, APIs, pharma, specialty chem. *Cipla (I–III), Emcure, Glenmark Life Sci., Cargill, Champion Organics.* | Not publicly reported (`[Proxy]`: ~60% small / 20% med / 20% large). High reactor/chemical safety need. |
| **Baramati (Ph I–II)** | Baramati (~5 km outside town) | RO Baramati (incl. ~60-ac Textile Park) | ~800 ha (~1,975–2,000 ac) | Dairy/food, 3-wheelers, forging, textiles. *Schreiber Dynamix, Piaggio, Ferrero, Bharat Forge (100 ac), ISMT, Godfrey Phillips.* | Not publicly reported. |
| **Jejuri & Add. Jejuri** | Purandar, NH-965 (~48–60 km SE) | RO Baramati / Pune network | ~231.75 ha orig.; **>1,063 ha** proposed Add. Jejuri | Steel rolling, paints, adhesives, pharma. *Berger Paints, Henkel, Fenix Process, Emmune, Inducare, Shalina, Precitech.* | Not publicly reported. |
| **Shirwal / Khandala / Kesurdi** | Khandala, **Satara** (NH-48 spillover) | Satara MIDC Div. | Not publicly reported as single total | Paints, robotics, HV cables, pharma pack. *Asian Paints, Wipro PARI, Finolex J-Power, Godrej & Boyce, Datwyler, Nipro, KSB, Rieter.* | Not publicly reported. *(Atlas Copco is Dapodi/Chakan; Bridgestone is Chakan/Talegaon.)* |
| **Pirangut (incl. Urawade)** | Mulshi, NH-753F (~18–20 km W of Hinjewadi) | Pune industrial pockets | Not publicly reported as unified MIDC ha | MSME precision eng., packaging machinery, chem. *Bobst India.* | Not publicly reported (`[Proxy]`: **200+** MSMEs). |
| **Hinjewadi (Ph 1–3)** | Mulshi, Pune West | RO Pune-II / IT Park | ~1,133 ha (~2,800 ac) | IT/ITeS, GCCs (*Infosys, TCS, Wipro, Cognizant, TechM, Dana Tech Ph-II*). | `[Proxy]`: **800+** companies, **4.5–5.0L** daily commuters. *Low priority for heavy LOTO.* |
| **Lonavala** | Maval/Mulshi hill region | No major MIDC estate | ~3,800 ha municipal *(not industrial)* | Tourism, hospitality, confectionery/chikki. | Not publicly reported. *Minimal factory priority.* |

**Additional Pune-District Notified MIDCs & Belts:** **Indapur MIDC** (~406.54–500 ha + 1,000 ac / ~404 ha expansion approved), **Khed City / SEZ** (~1,699 ha / ~4,200 ac, Kalyani–MIDC JV), **Sanaswadi** (NH-753F logistics/eng., private parks 7–23+ ha), **Shikrapur** (highway node), **Markal** (Alandi–Markal village 1,883.49 ha, private parks 5–50+ ha), **Rajgurunagar**, **Bhor**, and **Junnar**. *(Regional proxy: trade reports cite **15,000+ functioning units** across the broader Pune MIDC division — broader than DISH's **6,404** Factories Act-registered plants.)*

### 1.3 Regulatory Status (As of Late December 2026)

| Date | Legal Milestone | Reference |
| :--- | :--- | :--- |
| **Nov 21, 2025** | **Central Enforcement:** All 4 Labour Codes — incl. **OSH&WC Code, 2020 (Act 37)** — brought into force nationally, subsuming 13 acts under OSH Code (Factories Act 1948, CLRA 1970, ISMW 1979, Mines Act 1952). | PIB PRID `2192463` |
| **Dec 30, 2025** | Draft Central OSH Rules published (`G.S.R. 934(E)`) for 45-day consultation. | Gazette of India / PRS |
| **Apr 30 & May 5–6, 2026** | Maharashtra published **draft** *OSH&WC (Labour) Rules, 2026* (`Misc-1026/C.R.14/Lab-10`) & **draft** *Factories & Other Ports Rules, 2026* (`FAC 2026/CR No.07/Labour-4`); objection window closed June 2026. | MH Labour Dept / Joist |
| **May 8, 2026** | Final **Central OSH&WC Rules, 2026** notified (`G.S.R. 345(E)`), superseding 15 legacy central rule sets. | PRS India / Praans |
| **As of Dec 26, 2026** | **Maharashtra OSH Code State Rules remain at DRAFT stage** (Wages finalized Nov 5, 2026; IR finalized Dec 1, 2026). Legacy **Maharashtra Factories Rules (MFR), 1963** continue to apply wherever not inconsistent with the Code. | MH Labour Dept / Joist |

**Key Statutory Shifts Creating Buyer Urgency:**
- **Safety Officer Threshold:** Lowered from **1,000+ workers** (FA 1948 Sec. 40B / 1982 MH Rules) to **500+ workers** general / **250+ workers** hazardous process (OSH Code Sec. 22(2)).
- **Safety Committee:** Legacy FA 1948 Sec. 41G + MFR Rule 73-J mandates at **250+** (or **>50** dangerous/hazardous); OSH Code Sec. 22(1) mandates equal or greater worker representation.
- **General Penalty:** Raised from up to ₹1,00,000 (FA Sec. 92) to **₹2,00,000–₹3,00,000** (+₹2,000/day continuing, OSH Sec. 94).
- **Hazardous Process Breach:** OSH Sec. 102 — up to 2 yrs and/or **₹5,00,000** (+₹25,000/day; repeat >1 yr: 3 yrs and/or **₹20,00,000**).
- **Death / Serious Bodily Injury:** Minimum statutory fine jumped **20×** — from **₹25,000** (FA Sec. 92 proviso) to **₹5,00,000** (OSH Sec. 103, with courts able to award ≥50% of fine to victims' families).
- **ISO 45001 India Momentum:** **20,722 valid certificates** in 2025 ISO Survey (IAF CertSearch basis, **+46% YoY**, **4th globally**). *Note: 2024/2025 transition to IAF CertSearch makes pre-2024 YoY series discontinuous.*

### 1.4 Industrial Accident & Fatality Data (Scope-Separated!)

- **DGFASLI / DGOSH (Parliamentary returns, registered factories):**
  - 2022: **1,062 fatal** / **3,006 non-fatal**
  - 2023: **1,127 fatal** / **2,981 non-fatal** (+6.12% fatal)
  - 2024: **1,131 fatal** / **3,251 non-fatal** (+0.35% fatal)
  - **2024 Top States (Fatal):** Gujarat **188**, **Maharashtra 157** (13.88% of national total), Tamil Nadu **153**.
  - **Top Causes:** Falls from height (20–22%+), fire & explosions, contact/entrapment in **moving machinery & power presses**, electrocution, struck by falling objects.
- **NCRB ADSI ("Factory/Machine Accidents" — *different scope, DO NOT blend!*):** **684** (2022) and **670** (2023) — police FIR/unnatural-death head that classifies many industrial fires, falls, and electrocutions separately. Both datasets exclude the informal/unregistered MSME sector.
- **Maharashtra Legislative Assembly (Dec 2026 reply by Labour Minister Akash Fundkar):** **1,040 workers killed and 4,830 injured** across 2020–2025 (~173.3 deaths/yr avg; MLAs' question cited preliminary 1,031 / 4,893). Lawmakers flagged **"inadequate worker training for hazardous tools"** and "paperwork compliance."
- **Notable Verified Pune-Belt Incidents (2021–2026)** *(Note: Official Pune-only annual fatality series is not publicly reported on `mahadish.in`)*: **SVS Aqua, Pirangut** (Jun 2021, **18 dead**), **Talawade sparkling-candle unit** (Dec 2023, **14 dead** final toll), **Solu metal unit** (Feb 2024, **2 dead**), **Kurkumbh boiler blast** (Dec 2024, **1 dead**), **Chakan Nanekarwadi trolley crush** (Aug 2025, **1 dead, 2 injured**), **Ambika Powder Coating, Bhosari** (Nov 2025, **1 dead, 5–6 injured** — unregistered/unaudited, triggered state inspection drive), **Bhosari–Alandi Rd warehouse/chem fire** (Nov 2026, ₹53L damage, 0 casualties), **Kurkumbh Trimurti Pharma CCTV blast** (Nov 2026, toll unfinalized). *(Utility note: Sep 2026 Chinchwad 220-kV substation blast halted PCMC–Chakan grid operations.)*

### 1.5 Workforce Language & Literacy (Census 2011)

- **Pune District:** Population **9,429,408** (60.99% urban / 39.01% rural); Literacy **86.15%** (male 90.84%, female 81.05%; urban 89.45%, rural 80.98% — ~10.5%–19% gap where visual 3D outperforms text SOPs).
- **Pune Mother Tongue (Table C-16):** **Marathi 78.17%**, **Hindi 10.04%**, Urdu 1.89%, Kannada 1.40%, English negligible as mother tongue, Other ~8.50%.
- **Maharashtra Multilingual Bridge (Table C-17):** Statewide Marathi **68.84%**; bilingual/trilingual **~51.1%**; **~44%** of Marathi speakers know Hindi, while **~42%** of native Hindi speakers know Marathi (**~58% of Hindi speakers do NOT know Marathi**). English (all speakers 1st/2nd/3rd): **~1.61 Cr (~14.3%)** — **~85.7%** of Maharashtra does NOT speak English. *(Caveat: Census 2011 remains the latest complete official Census as of Dec 2026.)*

---

## 2. Online Market (India & Global), Pricing Benchmarks & Export Arbitrage

> Detailed primary file: [`research/online_market_and_pricing.md`](research/online_market_and_pricing.md)  
> **Scope Warning:** Never sum or blend estimates across research firms whose definitions differ (e.g., Global EHS spans a **>10× range** between `$8.64B` and `$91.1B` in 2025!).

### 2.1 Market Sizing by Scope (Scope-Separated)

| Segment | Firm | Scope Definition | Base Size | Forecast Size | CAGR |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Global EHS** | MarketsandMarkets (updated) | Software, hardware & core services | 2025: **$8.62B** (2026E: $9.28B) | 2032: **$13.97B** | **7.0%** (2026–32) |
| **Global EHS** | Fortune Business Insights | Software & core EHS solutions | 2025: **$8.64B** (2026E: $9.31B) | 2034: **$16.88B** | **7.72%** (2026–34) |
| **Global EHS** | Grand View Research | **Broader** (incl. engineering & consulting) | 2025: **$55.5B** (2026E: $59.1B) | 2033: **$95.7B** | **~7.1%** |
| **Global EHS** | IMARC Group | **Widest** (comprehensive OHS + env. spend) | 2025: **$91.1B** | 2034: **$168.4B** | **6.85%** (2026–34) |
| **Global EHS Software** | Research and Markets | Standalone SaaS/analytics only | 2025: **$2.27B** | 2030: **$4.02B** | **~12.17%** (2025–30) |
| **India EHS** | Grand View Research | Broad EHS services & solutions *(base yr n/a)* | *Not shown* | 2033: **$3,259.5M** | **9.2%** (2026–33) |
| **India EHS** | MarketsandMarkets | Narrower software/compliance *(base yr n/a)* | **$209.3M** | *Not shown* | **10.8%** |
| **Global Workplace Safety** | Mordor Intelligence | Hardware, PPE, software & **training services** | 2025: **$21.25B** (2026E: $23.87B) | 2031: **$41.28B** | **11.58%** (2026–31) |
| **Global 3D Animation** | Fortune Business Insights | Broad 3D (VFX, gaming, VR, AI workflows) | 2025: **$32.25B** (2026E: $36.27B) | 2034: **$92.85B** | **12.47%** (2026–34) |
| **Global 3D Animation** | IMARC Group | **3D Software ONLY** (excl. studio services) | 2025: **$16.4B** (2026E: $18.3B) | 2034: **$36.8B** | **9.08%** (2026–34) |
| **India 3D Animation** | Grand View Research | Local & outsourced animation/VFX | 2023: **$390.4M** | 2030: **$1,185.7M** | **17.5%** (2024–30) |
| **Global Corp. E-Learning** | Grand View Research | Digital learning platforms & content | **$104.3B** *(base yr n/a)* | 2030: **$335.0B** | **21.7%** |
| **India Corp. E-Learning** | MRFR | India corporate e-learning | **~$2.1B** *(base yr n/a)* | 2035: **$9.8B** | **~15%** |
| **Global Immersive / VR** | Mordor Intelligence | Standalone VR vs GVR broad VR $164.5B *(10× gap!)* | 2026: **$15.64B** | 2031: **$40.71B** | **21.08%** |

### 2.2 India Industrial Demand Signals & Online Channels

- **ASI 2024–25 (MoSPI):** Registered manufacturing employment hit **2.10 crore** (+7.19% YoY, adding >14 lakh workers); manufacturing GVA **~₹26.94 lakh crore** (~16%–17% of GDP); Maharashtra is in the top 5 states for both GVA and employment.
- **Udyam / UAP MSMEs (Nov 30, 2026, PIB):** **10.26 Cr** All-India (`45.54 Cr` emp.) · **1.27 Cr** Maharashtra (**~12.4%** share, `4.27 Cr` emp.); FY22–FY26 MH yearly manufacturing Udyam registrations totaled **18,71,493**.
- **PLI & EV Tailwinds:** Overall PLI (14 sectors): **>₹2.16L Cr** Dec 2025 (**>₹2.82L Cr** late 2026), **>14.39 lakh** jobs; **PLI-Auto**: ₹52,806 Cr inv.; **ACC Battery PLI**: ₹18,100 Cr outlay; **PM E-DRIVE**: ₹11,900 Cr outlay. **FY26 India EV registrations:** **2.55M** (+25.02% YoY, 8.64% penetration; `2,22,870` E-4Ws per EVreporter vs `2,08,157` E-cars per JMK Research).
- **Verified Acquisition Channels:** **IndiaMART** (43M active buyers, 8.7M suppliers, ₹1,569 Cr FY26 revenue; 3D safety listings ₹25k–₹45k/min), **LinkedIn India** (150M–160M+ members, ~60% surge in video uploads), **YouTube** (strong Hindi/Marathi toolbox-talk search demand), **Upwork/Fiverr** ($500–$3,000/min mid-tier freelance), **GeM** (PSU custom bids under Media/E-Learning), **WhatsApp Business** (500M–535M+ India users, ~15M SMB accounts; ideal for 10–15 MB sample clips).

### 2.3 Published Pricing Benchmarks & Export Arbitrage (FBIL Dec 24, 2026 FX)

| Benchmark Tier / Region | Local Published Rate (Per Finished Min) | INR Equivalent (FBIL Dec 2026) | Ratio vs India Mid-Tier CAD (`₹1.25L–₹2.50L`) | Gross Savings vs Local |
| :--- | :--- | :--- | :---: | :---: |
| **India — 2D Safety (Budget / Mid)** | ₹5k–₹20k / ₹40k–₹1.2L+ | ₹5k–₹1.2L+ | — | — |
| **India — 3D Safety (IndiaMART)** | ₹25,000 – ₹45,000 | ₹0.25L – ₹0.45L | — | Entry anchored |
| **India — 3D Mid-Tier CAD / Machine** | **₹1,25,000 – ₹2,50,000** | **₹1.25L – ₹2.50L** *($1,347–$2,693)* | **1.0× (baseline)** | — |
| **India — 3D Plant Walkthrough / CGI** | ₹2,00,000 – ₹8,00,000+ | ₹2.00L – ₹8.00L+ | — | — |
| **India — Custom VR Safety Module** | ₹6L–₹15L (pilot) / ₹15L–₹45L (process) | +₹50k–₹70k/headset | **5×–15×** costlier than ₹1L–₹3L video | — |
| **United States — Mid-Tier CAD 3D** | **$6,000 – $15,000** *(USD)* | ₹5.57L – ₹13.92L | **4.5× – 5.6×** | **77.6% – 82.0%** |
| **United Kingdom — Mid-Tier CAD 3D** | **£7,000 – £17,500** *(GBP)* | ₹8.30L – ₹20.75L | **6.6× – 8.3×** | **84.9% – 87.9%** |
| **Germany / EU — Mid-Tier CAD 3D** | **€8,000 – €20,000** *(EUR)* | ₹7.94L – ₹19.84L | **6.4× – 7.9×** | **84.3% – 87.4%** |
| **Dubai / UAE — Mid-Tier Machinery 3D** | **AED 20,000 – 60,000** *(AED)* | ₹5.02L – ₹15.05L | **4.0× – 6.0×** | **75.1% – 83.4%** |

*FX tailwind note:* Rupee depreciation from ~₹83–84/USD (older 2023–24 benchmarks) to **₹92.8311/USD** (Dec 24, 2026) adds **~10.5%–11.8%** more INR per export dollar. Realizable export pricing sits between IndiaMART domestic floors and local Western quotes once OSHA/HSE/DGUV accuracy, native VO, and NDA overhead are included.

*Global SaaS libraries:* **HSI** (acquired **SafetySkills** Sep 2022 / announced Oct 3, 2022) and **Vector Solutions** are **quote-based**. **SafetyCulture** lists **$0 (up to 10 users)** and **~$24/user/mo annual** (`~$29` monthly). Retail **OSHA 10/30** courses list **$59–$89** / **$149–$189**.

### 2.4 MSME Willingness-to-Pay Reality Check (₹15,000+ Single Video vs. Size-Tiered Combos)

> Full evidence & citations `S43`–`S56`: [`research/online_market_and_pricing.md`](research/online_market_and_pricing.md) (Section 8)

- **Apr 1, 2025 Revised MSME Limits (`S.O. 1364(E)`):** Micro **≤₹2.5 Cr inv / ≤₹10 Cr turnover**, Small **≤₹25 Cr / ≤₹100 Cr**, Medium **≤₹125 Cr / ≤₹500 Cr** *(exports excluded)*.
- **Extreme Micro Skew (Udyam + UAP):** **~99.3% Micro**, **~0.62% Small**, **~0.05% Medium**. Maharashtra all-sector proxy: `4.27 Cr ÷ 1.27 Cr =` **~3.36 reported workers/unit** *(all sectors, NOT manufacturing-only)*.
- **Verified Compliance & L&D Spend Anchors:**
  - **IS 14489:2018 Safety Audit:** ₹25k–₹50k small *(very small from ~₹18k)* · ₹50k–₹1.5L medium · ₹1L–₹3L+ MAH. Pressure vessel testing: ₹3k–₹15k/vessel.
  - **ISO 45001:2018 (MSME):** Yr 1 **₹30k–₹1.2L + GST**; Yr 2–3 surveillance **₹10k–₹25k/yr**.
  - **MSME ZED Subsidy:** **80% Micro / 60% Small / 50% Medium** (+₹10K joining reward).
  - **Pune/MH Safety Officer Salaries:** Entry ₹1.5L–₹3.5L · Mid **₹3.5L–₹7.5L/yr** · Senior ₹7L–₹15L+/yr.
  - **OSH Code Sec. 103 / Sec. 102:** **₹5L min fatality fine** (2× repeat); ₹25k/day continuing hazard breach.
  - **India Corporate L&D vs Global ATD:** India **~$156/seat (`₹14,482` at FBIL ₹92.8311)** *(formal corporate/GCC skewed)* vs ATD **2023: $1,283 / 2024: $1,254 / 2025: $846** (`~5.4×–8.0×` India).
- **Verdict:** Micro workshops (10–25 workers) resist ₹18k–₹35k for *one* standalone clip (comparable to an entire small IS 14489 audit). **Size-tiered combo packages solve this:** sell **Pack S (`₹12,000`)** to Micro/Small workshops, **Pack M (`₹48,000`)** to Medium Tier-2 plants, and **Pack L (`₹1,45,000`)** to Large/Tier-1/OEM builders — using 5 levers: EN/HI/MR bundling, shared 3D rig reuse, laminated shop-floor QR posters, ISO surveillance refreshers, and OEM/auditor B2B2B distribution.

---

## 3. Competitor Landscape — 25 Verified Companies Across 3 Tiers

> Detailed primary file: [`research/competitors_and_positioning.md`](research/competitors_and_positioning.md)  
> **Corporate Lineage Disclosures:**  
> - `†` **TECH EHS** (`#9`) & **CORE-EHS** (`#10`, ex ASK-EHS) share original ASK-EHS co-founding leadership (Udayan Sharma, Rakesh Kansara) in Surat.  
> - `‡` **SafetySkills** (`#17`) is a subsidiary of **HSI** (`#16`) — acquired September 2022, announced October 3, 2022.

| # | Company | Tier | HQ / City | Core Offering & Style | EN/HI/MR Verified? | Pricing Signal | Key Gap vs. Our Concept |
| :-: | :--- | :-: | :--- | :--- | :---: | :--- | :--- |
| 1 | **Vision Kraft** | T1 | Pune (Bhosari) | Live-action industrial film & safety | Local (n/a) | Quote-based | No 3D hazard/LOTO simulation |
| 2 | **IMEPL** | T1 | Pune & Mumbai | Corp./HSE films + 2D/3D hybrid | Not itemized | Quote-based | Agency overhead; not modular |
| 3 | **Dive Media** | T1 | Pune (Punawale) | Live-action corporate & safety | Not itemized | Quote-based | Live-action generalist, no 3D rig |
| 4 | **Creative Splash** | T1 | Pune | 2D/3D industrial & VFX animation | Not itemized | Quote-based *(₹10k–75k+ brackets)* | Not EHS/LOTO standardized |
| 5 | **Toolbox Studio** | T1 | Pune | Commercial 3D/2D & VFX | Not itemized | Quote-based | Not safety/EHS specialized |
| 6 | **Santanu Productions** | T1 | Mumbai & Thane | EHS/LOTO live + 3D films + dubbing | **Yes (EN/HI/MR)** | Quote-based | Mumbai base; agency pricing |
| 7 | **Green EHS Solutions** | T1 | Maval / Pune | On-site EHS audits, drills & training | Local (n/a) | Quote-based | Non-scalable live sessions *(ideal partner!)* |
| 8 | **Arcnic** | T1 | Chh. Sambhajinagar | 3D product viz & ad branding | Not itemized | Quote-based | Ad agency, no EHS/LOTO focus |
| 9 | **TECH EHS** `†` | T2 | Surat (+MUM/US) | EHS SaaS + 3D safety videos + audits | **Yes (EN/HI/MR)** | Quote-based | Enterprise suite; non-Pune HQ |
| 10 | **CORE-EHS** `†` | T2 | Surat | EHS/ESG + 3D/AR/VR + staffing | **Yes (EN/HI/MR)** | Quote-based | Enterprise scope; Surat HQ |
| 11 | **Dreamfoot** | T2 | Vadodara (+Pune/MUM) | Cinematic 3D/SOP/VR (Blender/Maya/UE) | EN/HI *(MR n/a)* | Quote-based *(Clutch <$10k)* | High-budget corporate positioning |
| 12 | **Pixverse Media** | T2 | Mehsana / Ahmedabad | ISO 9001:2015 3D safety & SOP films | Project-scoped | Quote-based | Gujarat HQ; no fixed MSME pack |
| 13 | **EFFE Animation** | T2 | Chennai | Photoreal 3D CGI, EHS & AR/VR | Project-scoped | Quote-based | Chennai HQ; enterprise quotes |
| 14 | **Village Talkies** | T2 | Bengaluru (+CHN/US) | 2D/3D explainers & safety videos | Project-scoped | Quote-based | Generalist marketing agency |
| 15 | **Safety Info Pvt. Ltd.** | T2 | Noida (Delhi-NCR) | Process safety + 3D facility/CAD | Project-scoped | Quote-based | Process majors; NCR HQ |
| 16 | **HSI** `‡` | T3 | Frisco, TX (USA) | EHS SaaS + OSHA video library | EN/ES/FR/DE/PT/TH | Quote-based | Generic US OSHA; no custom plant |
| 17 | **SafetySkills** `‡` | T3 | Oklahoma City (USA) | 1,000+ EHS courses + LMS (3D scenarios) | 30+ *(MR/HI unverified)* | Quote-based | Generic US OSHA; HSI subsidiary |
| 18 | **Vector Solutions** | T3 | Tampa, FL (USA) | Enterprise LMS + EHS library | Human + 40+ AI langs | Quote-based | Generic courses; enterprise seats |
| 19 | **Studio 52** | T3 | Dubai (+UK) | High-end HSE 2D/3D & live films | 40+ *(incl. HI; MR n/a)* | Quote-based *(Clutch $5k+ min)* | Very high GCC cost ($5k+ min) |
| 20 | **Industrial3D** | T3 | Tulsa, OK (USA) | Oil & gas CAD 3D, VR/AR & forensic | EN-primary | Quote-based | US cost; oil & gas niche |
| 21 | **Moxie Media** | T3 | New Orleans (USA) | 300+ safety courses + offline LMS | Course-dependent | Quote-based | Maritime/OSHA niche; no MR/HI |
| 22 | **Synthesia** | T3 | London, UK | AI avatar presenter SaaS | **Yes (140+, incl. MR)** | **$0 / $14–$99+/mo** | No 3D machines / pinch points |
| 23 | **HeyGen** | T3 | Los Angeles (USA) | AI avatar + Translate v2 lip-sync | **Yes (175+, incl. MR)** | **$0 / $24–$149+/mo** | No 3D machines / LOTO physics |
| 24 | **Meshy AI** | T3 | Sunnyvale, CA (USA) | Image/text-to-3D mesh generator | N/A | **$0 / ~$20–$100/mo** | Non-CAD artifacts; no rig/video |
| 25 | **Tripo AI** | T3 | Beijing (China) | Image/text-to-3D mesh generator | N/A | **$0 / ~$20/mo+** | Non-CAD artifacts; no rig/video |

*Co-opetition insight:* **Green EHS Solutions** (`#7`, Maval/Pune) and independent ISO 45001 auditors should be treated as **channel partners** (15% referral or white-label bundle) supplying statutory EHS sign-off while we supply the scalable 3D video deliverable.

---

## 4. Visual Style, Actual Blender 4.5 Renders & Gemini → Blender Pipeline

> Detailed primary file: [`research/gemini_blender_workflow.md`](research/gemini_blender_workflow.md) · Starter pipeline: [`workflow/README.md`](workflow/README.md)

### 4.1 Visual Style Target & Concept vs. Actual Renders

![Visual style spectrum comparing 2D icons, semi-realistic CAD-like 3D, and photoreal CGI — AI Conceptual Illustration](assets/images/style_spectrum.jpg)
*Figure 2 — **AI Conceptual Illustration**: Positioning our studio in the **middle sweet spot** — semi-realistic CAD-like industrial 3D (chamfered silhouettes, ISO 3864/7010 colors, zero uncanny-valley characters, fast EEVEE Next renders).*

![Hydraulic press pinch-point and LOTO concept illustration — AI Conceptual Illustration](assets/images/loto_pinch_concept.jpg)
*Figure 3 — **AI Conceptual Illustration**: Early storyboard mood reference for the hydraulic press pinch-point & LOTO narrative (not an actual Blender output).*

![Actual Blender 4.5.1 LTS Cycles OptiX hero render — 1920x1080, 96 spp](assets/images/blender_press_render.png)
*Figure 4 — **Actual Blender 4.5.1 LTS Cycles OptiX Render (`RTX 3060` + OIDN)** (`1920×1080`, `96 samples`, **`12.32 s`**, `2,620,801` B): World-scale `2.85 m` H-frame 100-ton hydraulic press built from `industrial_kitbash.blend` next to both rigged `1.72 m` variants (`Worker_MaintenanceTech` & `Worker_EHSSupervisor`) from `worker_library.blend`, featuring AO enamel wear, hex-bolt flanges & Fresnel pinch-point bounce light.*

![Actual Blender 4.5.1 LTS Cycles OptiX worker story frame — 1920x1080, 96 spp](assets/images/blender_worker_story_frame.png)
*Figure 5 — **Actual Blender 4.5.1 LTS Cycles OptiX Render (`RTX 3060` + OIDN)** (`1920×1080`, `96 samples`, **`15.04 s`**, `2,749,191` B): Mid-action story frame showing `Worker_MaintenanceTech` stepping to the control pedestal & light curtain while the red pinch-point warning pulses (`Stop ≠ Energy Isolation`).*

![Actual Blender 4.5.1 LTS Cycles OptiX LOTO frame — 1920x1080, 96 spp](assets/images/blender_press_loto_frame.png)
*Figure 6 — **Actual Blender 4.5.1 LTS Cycles OptiX Render (`RTX 3060` + OIDN)** (`1920×1080`, `96 samples`, **`14.10 s`**, `2,569,817` B): Unobstructed LOTO verification close-up showing hex-bolt flanges, scissor-jaw steel hasp, brass-shackle red padlock, DANGER tag, closed ball valve, green 0-bar pressure gauge, and yellow mechanical die safety prop block.*

- **Playable 32s 4-Camera Spoken Cycles Showcase MP4:** [`assets/videos/press_loto_cycles_story.mp4`](assets/videos/press_loto_cycles_story.mp4) (`workflow/output/videos/press_loto_cycles_showcase.mp4` — `h264`, `1280×720` `+faststart`, **`32.000 s`**, **`1,934,414` bytes / 1.84 MB**): 2s Title Card + 28s 4-camera Cycles OptiX story (`192` frames, `frame_step=4`, `16 spp`, `787.14 s` = `4.100 s/fr`) + 2s EHS Disclaimer Card, with spoken English **Windows SAPI5 (`Microsoft David Desktop`)** demo narration & UTF-8 `mov_text` captions. *(Commercial client EN/HI/MR deliverables use Sarvam AI / GCP WaveNet TTS.)*

### 4.2 End-to-End Architecture & API / TTS Hygiene

![Gemini to Blender 4.5 to FFmpeg Architecture Diagram — Verified SVG](assets/images/gemini_blender_architecture.svg)
*Figure 6 — **Verified Data Diagram (SVG)**: 8-stage pipeline from 8–10 shop-floor photos (including rear hydraulic packs!) through Gemini structured JSON, human spec check, Blender 4.5 LTS `bpy`, EN/HI/MR TTS + SRTs, FFmpeg 9.1 muxing, and mandatory EHS officer sign-off.*

![Editorial pipeline workflow illustration — AI Conceptual Illustration](assets/images/pipeline_concept.jpg)
*Figure 7 — **AI Conceptual Illustration**: Conceptual depiction of photo intake → structured AI spec → parametric 3D assembly → localized shop-floor MP4 delivery.*

- **Measured RTX 3060 Cycles OptiX Digital Cost (90s, EN+HI+MR, `₹93.00/USD` spot, MSEDCL `₹19.3024/kWh`):**
  - **Lean Hybrid-Loop Stack:** Gemini 2.5 Flash `₹4.60` + GCP WaveNet TTS free tier `₹0.00` + Blender/FFmpeg `₹0.00` + RTX 3060 Electricity (`1.28 kWh`) `₹24.75` = **`₹29.35`**.
  - **Buffered 2× Full 720p Stack (2027 std rates `$1.50/$7.50` + 3× retries):** Gemini `₹48.13` + Sarvam Bulbul V4 Flash (`5K × ₹2/1K`) `₹10.00` + RTX 3060 Electricity (`3.76 kWh`) `₹72.65` = **`₹130.78`** *(business model conservatively budgets `₹122/90s clip` inside multi-clip packs)*.
- **Phase 0 Free Gemini API vs. Paid Client Mode:** Use `--mode free-public-test` strictly for public OEM catalogs or synthetic test photos (check live per-project RPM/TPM/RPD quotas at `https://aistudio.google.com/rate-limit`). Switch to `--mode paid-client --confirm-paid-billing` before uploading ANY real client NDA photo (India unpaid tier allows Google model training/human review).
- **3-Tier World-Scale Calibration (`1 unit = 1 m`, `1.72 m` worker anchor):** Tier A (tape-measured `H×W×D` + A4/1m marker) · Tier B (straight-on `--ref-front`/`--ref-side` orthographic silhouette planes) · Tier C (OEM catalog envelope sheet).
- **CRITICAL Privacy & Licensing Gates:**
  - **Gemini API Unpaid Tier (India):** Data **may be used to improve Google products and reviewed by humans** (EEA/CH/UK exempt; India is NOT). **ALWAYS enable Cloud Billing / Paid Tier** before uploading any client photo (`--confirm-paid-or-public` guard built into `generate_spec_gemini.py`).
  - **TTS Commercial Hygiene:** **`edge-tts` has NO commercial rights** — prototyping ONLY. Ship paid videos exclusively with **Google Cloud TTS WaveNet** (4M free/mo), **Sarvam AI Bulbul V4 Flash** (₹2/1K chars), **Azure AI Speech** (500K free/mo), **ElevenLabs Paid** (Starter+), or self-hosted **Indic Parler-TTS (Apache 2.0)**.
  - **Devanagari Subtitles:** Soft UTF-8 `mov_text` muxing avoids shaping bugs; if hard-burning subs, specify `Nirmala UI` or `Noto Sans Devanagari` and verify matras frame-by-frame.

### 4.3 Sample Trilingual Narration Cues (`workflow/examples/hydraulic_press_loto.json`)

| Cue | Time | English (`en-IN`) | Hindi (`hi-IN`) | Marathi (`mr-IN`) |
| :-: | :---: | :--- | :--- | :--- |
| **N1** | `0.5–11.5s` | A 100-ton hydraulic press delivers massive crushing force. Before clearing a jam or servicing dies, never rely on the Stop button or light curtain alone. | 100-टन हाइड्रोलिक प्रेस भारी दबाव से काम करती है। जाम हटाने या डाई की मरम्मत से पहले केवल स्टॉप बटन या लाइट कर्टन पर कभी भरोसा न करें। | 100-टन हायड्रॉलिक प्रेस अतिशय प्रचंड दाबाने काम करते. जॅम काढण्यापूर्वी किंवा डाय दुरुस्तीपूर्वी फक्त स्टॉप बटण किंवा लाइट कर्टनवर कधीही अवलंबून राहू नका. |
| **N4** | `43.0–58.0s` | Step three: turn the main electrical disconnect switch to OFF and close the hydraulic supply valve. Step four: snap on a hasp, your personal red padlock, and your completed Danger tag. | कदम तीन: मुख्य इलेक्ट्रिकल डिस्कनेक्ट स्विच OFF करें और हाइड्रोलिक सप्लाई वाल्व बंद करें। कदम चार: हैस्प, अपना लाल ताला और 'खतरा — चालू न करें' टैग लगाएं। | पायरी तीन: मुख्य इलेक्ट्रिकल डिस्कनेक्ट स्विच OFF करा आणि हायड्रॉलिक सप्लाय व्हॉल्व्ह बंद करा. पायरी चार: हॅस्प, तुमचे स्वतःचे लाल कुलूप आणि 'धोका — चालू करू नका' टॅग लावा. |
| **N6** | `75.0–89.0s` | Step six: try the start button to verify zero movement, then return it to neutral. One person, one lock, one key — zero energy saves lives. | कदम छह: स्टार्ट बटन दबाकर ट्राई-आउट करें कि कोई गति न हो, फिर स्विच को न्यूट्रल पर लाएं। एक व्यक्ति, एक ताला, एक चाबी — शून्य ऊर्जा ही जीवन बचाती है। | पायरी सहा: कोणतीही हालचाल होत नाही याची खात्री करण्यासाठी स्टार्ट बटण दाबून तपासा, नंतर स्विच न्यूट्रलवर ठेवा. एक व्यक्ती, एक कुलूप, एक किल्ली — शून्य ऊर्जाच जीव वाचवते. |

### 4.4 Verified Workstation Execution Evidence (`2026-12-27`, v4 RTX 3060 OptiX)
- **Reusable `.blend` Libraries:**
  - `workflow/assets/industrial_kitbash.blend` (**`1,974,715` B / 1.97 MB** — **87 BMesh machined objects**, **24 procedural PBR materials**).
  - `workflow/assets/worker_library.blend` (**`1,821,337` B / 1.82 MB** — **3 armature-rigged `1.72 m` variants**: `Worker_Operator`, `Worker_MaintenanceTech`, `Worker_EHSSupervisor`).
- `py_compile`: Passed cleanly across all **7** Python scripts under `workflow/`.
- Schema validation (`v2.0.0`): `hydraulic_press_loto.json` validated (`engine=CYCLES, worker_ref=1.72m, components=9, loto_steps=6, langs=['en', 'hi', 'mr']`).
- Blender 4.5.1 LTS (`CYCLES` `OPTIX` + `OPENIMAGEDENOISE`): Rendered 3× **`1920×1080` `96`-spp** PNGs (`12.32 s` / `15.04 s` / `14.10 s`).
- 32s 4-Camera Spoken Showcase MP4 (`workflow/scripts/build_v4_showcase_mp4.py`): **`assets/videos/press_loto_cycles_story.mp4`** & `workflow/output/videos/press_loto_cycles_showcase.mp4` (`h264`, `1280×720` `+faststart`, `aac` SAPI5 `Microsoft David Desktop` demo audio, `mov_text` `eng`, **`32.000 s`**, **`1,934,414` bytes / 1.84 MB**).
- Marathi Still Preview MP4: **`workflow/output/videos/hydraulic_press_loto_mr.mp4`** (`h264` 1280×720 + `aac` + UTF-8 `mov_text` `mar` subtitles, **`90.000000 s`**, **`1,520,929` bytes**). *(Replace demo SAPI5 / silent stub audio with commercial Sarvam AI / GCP WaveNet TTS before client release.)*

---

## 5. Zero-Funding Business Model, Unit Economics, Risks & 12-Month Roadmap

> Detailed primary file: [`research/business_model_and_gtm.md`](research/business_model_and_gtm.md)

### 5.1 Size-Tiered Combo Packages & Unit Economics Matrix (v2, Excl. 18% GST Where Applicable)

*(API/TTS/RTX 3060 power buffered at exact **`₹130.78 / 90s clip`** measured `2× 720p` Cycles OptiX: Pack S 2 clips `₹261.56`, Tier B 1 clip `₹130.78`, Pack M 3 clips `₹392.34`, Pack L 6 clips `₹784.68`, Export 3 clips `₹392.34`. Fixed overhead `₹7,061–₹13,061/yr`; break-even uses `₹13,061/yr` cash & `₹6,13,061/yr` with `₹50k/mo` draw.)*

| Package Tier | Target Buyer & Scope | Price | Var Cost | CM (Pre-Labor) | Hrs & ₹/hr | BE (Cash / ₹50k Draw) |
| :--- | :--- | ---: | ---: | ---: | :---: | :---: |
| **Pack S (Starter)** | 10–40 worker Micro; 2×45s + 1 lang + 2 QR posters | **₹12,000.00** | ₹641.56 | **₹11,358.44** (`94.7%`) | 6h · ₹1,893.07/h | **2** (`1.15`) / **54** (`53.97`) |
| **Single Tier B** | One-off 90–120s custom + EN/HI/MR + site visit | **₹35,000.00** | ₹2,430.78 | **₹32,569.22** (`93.1%`) | 18h · ₹1,809.40/h | **1** (`0.40`) / **19** (`18.82`) |
| **Pack M (Flagship)** | 50–250 worker Med; 3×90s (1 rig) + EN/HI/MR + QR + checklist | **₹48,000.00** | ₹3,892.34 | **₹44,107.66** (`91.9%`) | 22h · ₹2,004.89/h | **1** (`0.30`) / **14** (`13.90`) |
| **Pack L (Enterprise/OEM)** | 250–500+/OEM; 6×90s + EN/HI/MR + SCORM + annual edits | **₹1,45,000.00** | ₹10,084.68 | **₹1,34,915.32** (`93.0%`) | 48h · ₹2,810.74/h | **1** (`0.10`) / **5** (`4.54`) |
| **Export 3-Clip ($2,400)** | US/UK/EU/GCC remote; 3×90s EN (`₹93/USD` ref) | **₹2,23,200.00** | ₹1,892.34 | **₹2,21,307.66** (`99.2%`) | 22h · ₹10,059.44/h | **1** (`0.06`) / **3** (`2.77`) |

- **Benchmark Gaps:** **Pack M** (`~₹10,667/min`) sits **`~91.5% below`** the ₹1.25L/min mid-tier floor (`~95.7%` vs ₹2.5L/min); **Pack L** (`~₹16,111/min`) sits **`~87.1% below`** floor (`~93.6%` vs ₹2.5L/min); **Single Tier B** sits **`~81–86% below`** floor (`~81–93%` vs ₹1.25L–₹2.50L/min range).
- **Sweet-Spot Run-Rate:** **12 × Pack M + 2 × Pack L** per year (14 orders total) = **`₹8.66L` gross revenue** and **`₹7,99,122.56` pre-tax net contribution** — comfortably above a `₹50k/mo` draw!
- **Bare-Bones Annual Fixed Overhead:** Hostinger `.in` renewal **`₹1,061/yr`** + Cloudflare Pages **`₹0`** + Udyam **`₹0`** (`udyamregistration.gov.in`) + GST govt fee **`₹0`** (`gst.gov.in`) + Optional NDA/CA/Email buffer **`₹6,000–₹12,000`** = **`₹7,061 – ₹13,061 / yr`**.
- **Regulatory Thresholds:** Free **Udyam** Day 1 (Apr 1, 2025 limits `S.O. 1364(E)`). **GST** mandatory in Maharashtra for services above **₹20L** annual aggregate turnover (voluntary earlier if Tier-1 OEMs require GSTIN/ITC).

### 5.3 Legal, Safety Guardrails & Key Risks
1. **Mandatory EHS Sign-Off & Disclaimer:** Videos are illustrative training aids, NOT engineering certifications or statutory audits. Client EHS officer signs written verification against OEM manual/P&ID before shop-floor release.
2. **Confidential IP & Paid Gemini API:** Mutual 1-page NDA before photographing dies/fixtures; Paid Gemini API strictly enforced for all client photos.
3. **Key Risks:** (a) AI hallucinating hidden valves → mandatory rear photo + `inferred_requires_check` tag; (b) `edge-tts` commercial violation → strict TTS provenance log; (c) Solo founder credibility vs incumbents (`Santanu`, `Dreamfoot`, `CORE-EHS`) → solve via 2 founding Pune pilot case studies + certified EHS consultant partnerships.

### 5.4 12-Month Roadmap (v2/v4 Combos & Client Pitch Kit)
- **Months 1–2 (Foundation):** Register free Udyam, `.in` + Cloudflare Pages site, build 3 public-ref archetype rigs (`--mode free-public-test`), polish 32s Cycles LOTO reel, use `pitch/` Kit (NDA, A4 QR poster, outreach scripts). *(Outlay ~₹1.1k–₹3k.)*
- **Months 3–4 (Pune MIDC Combos):** Outreach to 100 Bhosari/Chakan plants + 10 EHS consultants; close **2× Pack S (₹24k) + 2× Pack M (₹96k)** = **₹1.20L revenue** (cash break-even cleared).
- **Months 5–8 (Reuse & Enterprise/OEM):** Close **6× Pack M (₹2.88L) + 2× Pack L (₹2.90L)**; launch YouTube MR/HI/EN shorts & QR-poster upsell *(+₹5.78L; ₹6.98L cumulative)*.
- **Months 9–12 (Portal & Export):** Launch photo/PDF intake portal on Cloudflare Pages; close **2–4 Export 3-Clip Packs ($2,400 ea)**; register GST proactively before crossing ₹20L run-rate *(target ₹12L–₹20L/yr run-rate)*.

**Ready-to-Send Client Pitch Kit (`pitch/`):**
- [Interactive Client Pitch Deck / Proposal](pitch/index.html)
- [Printable A4 LOTO QR Poster (EN / MR / HI)](pitch/loto_qr_poster.html)
- [EN / HI / MR Outreach Scripts (WhatsApp, Visit, LinkedIn, Email + 15% Partner)](pitch/outreach_scripts.md)
- [1-Page NDA, 8-Photo Capture & EHS Sign-Off Checklist](pitch/intake_and_signoff_checklist.md)

---

## 6. Consolidated Source Registry

Complete source tables with exact access dates (`2026-12-26`) and verbatim citations live in each verified module:
1. **Pune MIDCs, Regulation, Accidents & Census 2011:** [`research/pune_midc_and_regulation.md`](research/pune_midc_and_regulation.md) — 42 verified sources (`mahadish.in`, PIB PRID `2192463`, PRS India `G.S.R. 345(E)`, MH Labour Dept draft rules, Lokmat Times MH Assembly Dec 2026, DGFASLI/DGOSH, NCRB ADSI, ISO Survey 2025, Census 2011 C-16/C-17, MIDC portals).
2. **Market Sizing, Demand & Pricing Benchmarks:** [`research/online_market_and_pricing.md`](research/online_market_and_pricing.md) — 50+ verified sources (`S1–S42`: MarketsandMarkets, Fortune Business Insights, Grand View Research, IMARC, Mordor Intelligence, PIB/MoSPI ASI 2024–25, PIB Udyam Nov 30, 2026, PLI, Vahan/EVreporter/JMK, IndiaMART FY26 IR, FBIL Dec 24 & Dec 17, 2026 FX, Arise3D, Content Cabinet, Qodequay, SafetyCulture, HSI/SafetySkills).
3. **Competitor Analysis (25 Brands):** [`research/competitors_and_positioning.md`](research/competitors_and_positioning.md) — 34 verified sources (all 25 official websites + DC Advisory HSI→SafetySkills Oct 2022 + ZaubaCorp/Verdantix TECH EHS/CORE-EHS corporate filings + Clutch/G2/Trustpilot).
4. **Gemini + Blender 4.5 Technical Workflow:** [`research/gemini_blender_workflow.md`](research/gemini_blender_workflow.md) — 15 verified sources (`ai.google.dev` pricing & terms, GCP TTS, Azure Speech, Sarvam AI, ElevenLabs, `ai4bharat/indic-parler-tts`, `rany2/edge-tts`, Blender 4.5 LTS, OSHA 29 CFR 1910.147, ISO 3864-1, MSEDCL MERC Case 75/2025).
5. **Business Model, Unit Economics & GTM:** [`research/business_model_and_gtm.md`](research/business_model_and_gtm.md) — 12 verified sources (`udyamregistration.gov.in`, `gst.gov.in`, Hostinger `.in`, Cloudflare Pages, Arise3D, Content Cabinet, Gemini Terms, MSEDCL, Wise Dec 2026, Sarvam AI, GCP TTS, `edge-tts`).

### Quick Direct Links to Key Primary Authorities
- DISH Maharashtra: <https://mahadish.in>
- PIB Four Labour Codes (Nov 21, 2025): <https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2192463>
- Lokmat Times MH Factory Toll (2020–2025, Dec 2026): <https://www.lokmattimes.com/state/1040-workers-killed-4830-hurt-in-maharashtra-factories-between-2020-2025-minister-fundkar/>
- Official Udyam MSME Portal (₹0 fee): <https://udyamregistration.gov.in>
- Official GST Portal (₹0 govt fee): <https://www.gst.gov.in/>
- Gemini API Pricing & Privacy Terms: <https://ai.google.dev/gemini-api/docs/pricing> · <https://ai.google.dev/gemini-api/terms>
- Blender 4.5 LTS Release Notes: <https://www.blender.org/download/releases/4-5/>
- Sarvam AI Bulbul TTS Pricing: <https://www.sarvam.ai/api-pricing>
- Google Cloud TTS Pricing: <https://cloud.google.com/text-to-speech/pricing>
- OSHA 29 CFR 1910.147 (LOTO reference): <https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147>
- Cloudflare Pages Free Tier: <https://pages.cloudflare.com/>
