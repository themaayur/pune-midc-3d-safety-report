# Business Model, Unit Economics & Zero-Funding GTM Plan (Pune MIDC → Online Portal)

**Date:** 2026-12-26  
**Founder Constraint:** Zero external funding / solo founder / minimal personal cash outlay  
**Model Evolution:** Hybrid DFY Custom Safety Video Service (Pune MIDCs first) → Annual Compliance Retainer → Productized Online Ordering Portal / Semi-Automated Pipeline  

> **Transparency Note:** All proposed pricing tiers, hourly estimates, conversion assumptions, and founder living-draw targets below are **clearly labeled illustrative operating assumptions**, anchored against **verified market benchmarks**, **verified API/hosting/tariff rates**, and **official Indian regulatory thresholds** (Sources in Section 8).

---

## 1. Strategic Thesis: Why Hybrid DFY First (Not Pure SaaS Day 1)

With zero funding and a solo founder:
- Building a fully automated self-serve web SaaS before closing paying factories risks months of unpaid engineering and exposes clients to **AI-hallucinated safety errors** with high liability.
- Conversely, **Pune MIDC factories (Bhosari, Chakan, Talegaon, Ranjangaon, Kurkumbh, Pirangut)** pay for **done-for-you outcomes**: recognizable 3D visuals of *their* machine, Marathi/Hindi/English shop-floor clarity, and fast turnaround at MSME-reachable pricing.
- Every DFY video simultaneously builds our **modular Blender kitbash asset library** (presses, CNC doors, conveyors, valves, guards, LOTO kits), driving production hours down from ~18 hrs/video early on toward ~6–8 hrs/video — setting up a **productized online ordering portal** by Months 9–12 without needing VC capital.

---

## 2. Three-Phase Business Model Evolution

```mermaid
flowchart LR
    P1["Phase 1 (Months 1-4)\nDFY Custom Service\nPune MIDC Pilots & Case Studies"] --> P2["Phase 2 (Months 5-8)\nAnnual Compliance Retainers\n+ Machine-Library Reuse"]
    P2 --> P3["Phase 3 (Months 9-12)\nProductized Online Portal\n(Upload Photos -> Quote -> EN/HI/MR MP4\n+ India/Global Export Orders)"]
```

- **Phase 1 — Done-For-You (DFY) Local Service:** Solo founder visits Pune MIDC unit (or receives 8–10 photos), runs Gemini + Blender 4.5 + EN/HI/MR TTS pipeline, delivers signed-off MP4s. Focus: **3–5 real case studies + cash flow**.
- **Phase 2 — Compliance Retainer & OEM Bundles:** Convert completed plants to annual refresher/update retainers (new machine lines, incident-response quick clips, contractor onboarding packs). Target **machine-builder OEMs** who ship presses/CNCs across India and need reusable customer operating/safety videos.
- **Phase 3 — Productized Online Ordering Portal:** Static Cloudflare Pages front-end (`₹0/mo`) + structured photo-upload intake form + fixed-price menu for standard machine archetypes (Hydraulic Press, CNC Turning/VMC, Injection Molding, Overhead Crane, Forklift Aisle, Electrical Panel LOTO). Human-in-the-loop EHS QA stays mandatory before final release.

---

## 3. Illustrative Pricing Tiers vs Verified Market Benchmarks

**Verified India Market Benchmark (2025–2026):**
- Basic / Standard 3D safety animation: **`₹80,000 – ₹1,25,000 / min`**
- Mid-tier industrial safety / SOP process animation: **`₹1,25,000 – ₹2,50,000 / min`**
- High-end photorealistic plant simulation: **`₹2,50,000 – ₹4,00,000+ / min`**
- Multilingual voiceover add-on (studio): **`₹8,000 – ₹30,000` per extra language** (+ 18% GST where applicable).

**Our Illustrative Solo-Founder Tiers (Zero-Funding Launch Menu — excl. GST when applicable):**

| Tier | Scope | Illustrative Price | Effective ₹ / min | Benchmark Gap |
| :--- | :--- | ---: | ---: | :--- |
| **Tier A: Pilot / Single-Hazard Micro-Clip** | 60–90 sec, 1 language (MR or HI or EN), remote photos (no site visit), 1 revision round | **`₹18,000`** | ~₹12,000–₹18,000/min | Entry wedge for MSMEs & cold-outreach proof |
| **Tier B: MIDC Standard LOTO / SOP Video** | 90–120 sec (1.5–2 min), **all 3 languages (EN + HI + MR)**, 1 Pune MIDC site visit + photo capture, SRTs, 2 revision rounds | **`₹35,000`** | ~₹17,500–₹23,333/min | **~81–86% below** ₹1.25L/min mid-tier floor (**~81–93%** below full ₹1.25L–₹2.50L/min range) |
| **Tier C: Annual Plant Compliance Retainer** | 4 custom/updated 90-sec 3-language modules per year + minor text/signage updates + priority 5-day incident clip slot | **`₹90,000 / yr`** | ~₹15,000/min (avg) | Predictable recurring cash flow (`₹22,500/module`) |
| **Tier D: Export / Global Remote Pack (USD)** | 90-sec semi-realistic CAD-like 3D safety clip, English (`en-US`/`en-GB`), remote photos/CAD | **`$650 – $950`** *(~₹60.5K–₹88.4K)* | ~$433–$633/min | Priced below Western studio rates (`₹93/USD` ref) |

> *Pricing discipline rule:* Do NOT discount below `₹15,000` for custom work once the first 2 proof-of-concept pilots are complete. Clients associate ultra-cheap (`₹3K–₹5K`) safety videos with unreliable shortcuts; sell **speed, Pune local understanding, Marathi accuracy, and clean CAD-like clarity**.

---

## 4. Unit Economics, Fixed Overhead & Break-Even Math

### 4.1 Per-Video Unit Economics — Tier B (`₹35,000` Standard 90-sec EN+HI+MR Video)

| Line Item | Amount (INR) | Calculation / Basis |
| :--- | ---: | :--- |
| **Revenue per Video (Illustrative)** | **`₹35,000`** | Tier B price (before GST if registered) |
| Gemini API + TTS + Local Electricity (Buffered) | `-₹122` | From `gemini_blender_workflow.md` (`₹48.13 + ₹10.00 + ₹63.69 = ₹121.82`) |
| Local Pune MIDC Site Visit Travel (Illustrative) | `-₹800` | Round-trip fuel/cab estimate (Bhosari / Chakan / Pimpri corridor) |
| Native Language / QA Contingency (Optional) | `-₹1,500` | Freelance MR/HI proofreader or extra TTS credits buffer |
| **Total Direct Variable Cost** | **`₹2,422`** | Conservative cash cost per video |
| **Gross Contribution Margin (Pre-Founder Labor)** | **`₹32,578`** | **`93.1%`** (`32,578 / 35,000`) |
| **Founder Time Estimate (Illustrative)** | **18 hours** | 2 hr site visit + 2 hr spec/Gemini + 8 hr Blender + 2 hr TTS/FFmpeg + 2 hr revisions + 2 hr client comms |
| **Effective Hourly Return (Pre-Fixed Overhead)** | **`₹1,810 / hr`** | `₹32,578 / 18 hrs` |

*Asset-reuse upside:* Once the hydraulic press / CNC / conveyor kitbash rigs are built, Blender assembly hours drop from ~8 hrs → ~3–4 hrs (total ~13 hrs/video → **`₹2,506 / hr`** effective return!).

### 4.2 Bare-Bones Zero-Funding Annual Fixed Overhead (Verified Items)

| Expense Item | Verified Cost (INR / yr) | Source / Notes |
| :--- | ---: | :--- |
| `.in` Domain Registration Renewal | **`₹1,061`** | Hostinger standard renewal `~₹899/yr` + 18% GST (1st-yr promo often lower if bundled) |
| Static Website & Portfolio Hosting | **`₹0`** | Cloudflare Pages Free Tier (unlimited static requests/bandwidth, 500 builds/mo, free custom domain SSL) |
| Udyam MSME Registration | **`₹0`** | Official portal **`udyamregistration.gov.in`** — lifetime valid, zero govt fee! *(Avoid paid middleman clones!)* |
| GST Registration (Govt Filing Fee) | **`₹0`** | Official portal **`gst.gov.in`** — statutory fee ₹0 *(CA assistance optional if hired)* |
| Misc. Business Email / CA / Legal Templates (Illustrative Buffer) | **`₹6,000 – ₹12,000`** | Optional starter legal NDA review + annual ITR/accounting support |
| **Total Annual Fixed Cash Overhead** | **`₹7,061 – ₹13,061 / yr`** | Assumes existing workstation PC, smartphone, and home broadband |

### 4.3 Break-Even Video Count (Exact Arithmetic)

1. **Cash-Overhead Break-Even:**  
   `₹13,061 ÷ ₹32,578 = 0.40 videos` → **1 single Tier B paid video covers the entire year's fixed cash overhead!**
2. **Solo-Founder Living-Draw Break-Even (Illustrative Target = `₹50,000 / mo` = `₹6,00,000 / yr`):**  
   `(₹6,00,000 + ₹13,061) ÷ ₹32,578 = 18.82` → **~19 Tier B videos per year (~1.6 videos / month)**.
   - At 18 hrs/video, 1.6 videos/month requires **~29 production hours/month**, leaving >120 hours/month for MIDC sales, site visits, kitbash reuse, and building the online portal!
3. **Capacity Ceiling (Solo Founder, 120 production hrs/mo ÷ 13 hrs/video reused):**  
   Up to **~8–9 videos/month** (`~₹2.8L–₹3.1L/mo` illustrative gross revenue) before needing a freelance Blender artist or part-time Marathi/Hindi QA assistant.

---

## 5. India Regulatory & Tax Thresholds (Verified Late 2026)

| Requirement | Verified Rule / Threshold | Action Trigger for Solo Founder |
| :--- | :--- | :--- |
| **MSME Udyam Registration** | Free on **`udyamregistration.gov.in`**; Micro = investment ≤ ₹2.5 Cr & turnover ≤ ₹10 Cr (Small ≤ ₹25 Cr / ₹100 Cr; Medium ≤ ₹125 Cr / ₹500 Cr). | Register Day 1 (free; helps credibility on factory vendor onboarding forms & MSME delayed-payment protections). |
| **GST Registration (Services, Maharashtra)** | Mandatory once aggregate annual PAN-India turnover exceeds **₹20 Lakhs** (₹10L in Special Category States; ₹40L applies to *exclusive goods*, NOT services). Mixed supplies = ₹20L threshold. | Start **unregistered** below ₹20L ONLY if clients accept non-GST invoices; consider voluntary registration if Tier-1 automotive plants require GSTIN for vendor registration & Input Tax Credit (18% GST on services). |
| **Business Structure** | Solo Proprietorship initially (lowest compliance cost, PAN + Udyam + current account). | Upgrade to LLP / Pvt Ltd only when recurring revenue justifies audit costs or external partners join. |

---

## 6. Zero-Ad-Budget Pune MIDC Go-To-Market (GTM) Plan

### Target Ideal Customer Profile (ICP) — First 90 Days
- **Auto / Sheet-Metal / Forging / Plastics Tier-2 & Tier-3 plants** in **Bhosari (PCMC), Chakan Phases I–V, Talegaon, and Pirangut** with 50–500 workers operating hydraulic/power presses, CNC machines, shearing lines, and overhead cranes.
- **Decision Makers:** EHS Manager / Safety Officer, Plant Head, HR/Admin Head (handles induction & contractor onboarding), and OEM Sales Heads (machine builders who need customer training videos).

### Zero-Rupee Outreach Engine
1. **Build 1 Killer Flagship Sample (Already Started!):** Polish our hydraulic press LOTO render (`assets/images/blender_press_render.png` + `blender_press_loto_frame.png`) into a crisp **60-second EN + HI + MR demo reel** hosted on YouTube (unlisted/public) and compressed under 12 MB for direct **WhatsApp playback**.
2. **Walk-In + LinkedIn + Cold WhatsApp Sequence (Local Trust Advantage):**
   - Map 100 MIDC units via Google Maps + publicly listed MCCIA/MIDC directories (filter for press shops, sheet metal, die casting, engineering).
   - Send **concise Marathi/English message**: *"We turn 8 photos of your press/CNC into a 90-second Marathi + Hindi + English LOTO safety video for worker induction — sample attached (10 MB). Happy to do a 10-min walkthrough near Bhosari/Chakan."*
   - Offer **2 "Founding Case Study" Pilots** at `₹18,000` (or one small free 30-sec snippet for a high-logo plant in exchange for written testimonial + anonymized portfolio permission!).
3. **Piggyback EHS Consultants & ISO 45001 Auditors:** Independent safety auditors in Pune visit dozens of plants yearly and lose deals/time translating SOPs into Marathi visuals. Offer them a **15% referral commission or white-label bundle**.
4. **Online Channels (Months 4–12, Zero Ad Spend):**
   - **YouTube SEO:** Publish generic educational shorts (*"Hydraulic Press LOTO in Marathi"*, *"CNC Interlock Bypass Hazard Hindi"*) driving inbound leads from India & GCC.
   - **IndiaMART free listing + LinkedIn weekly carousels** (before/after: machine photo → semi-realistic Blender CAD render!).
   - **Upwork / Fiverr selective export bids** targeting US/UK/Middle East EHS teams once portfolio has 4+ real samples.

---

## 7. Legal, Safety Liability & IP Protection Guardrails

> *Not formal legal advice — have a Pune corporate/commercial lawyer review your standard service agreement before signing enterprise POs.*

1. **Mandatory EHS Disclaimer (Every Contract & Every Video End-Card):**  
   State clearly that videos are **illustrative training aids**, NOT engineering certifications, statutory safety audits, or replacements for certified EHS officer sign-off under the Factories Act 1948 / Maharashtra Factories Rules 1963 / OSH Code provisions. Client accepts final responsibility for verifying exact machine-specific energy isolation points against OEM manuals.
2. **Client IP, Photo Privacy & NDA:**  
   - Sign a mutual 1-page NDA before photographing proprietary dies, CNC fixtures, or client-branded assembly lines.
   - Blur/crop worker faces and plant serial tags unless written release is obtained.
   - **Mandatory Paid Gemini API Billing** before uploading ANY client photo (unpaid Gemini API terms permit Google model-training/human review!).
   - Store project assets locally (encrypted disk + offline backup) and delete raw site photos upon client request after handover.
3. **Portfolio Reuse Clause:**  
   Separate **generic machine kitbash geometry** (retained by studio — e.g., generic H-frame press, standard padlock/hasp) from **client-specific proprietary tooling/logos/brand marks** (owned exclusively by client upon full payment).
4. **TTS Commercial Licensing Hygiene:**  
   Maintain a clean provenance log per video showing which commercial TTS tier (`GCP WaveNet`, `Azure F0/PayG`, `Sarvam Bulbul`, `ElevenLabs Paid`, or `Indic Parler-TTS Apache 2.0`) generated each track — **zero `edge-tts` audio in paid deliverables**.

---

## 8. 12-Month Solo-Founder Milestone Roadmap

| Period | Primary Objective | Concrete Measurable Targets | Cumulative Cash Check (Illustrative) |
| :--- | :--- | :--- | :--- |
| **Months 1–2** | Foundation & Flagship Demo | Register free **Udyam**; buy `.in` domain + Cloudflare Pages site; finish 60-sec EN/HI/MR hydraulic press LOTO demo reel; draft 1-page NDA + EHS sign-off form. | Outlay `~₹1.1K–₹3K` (pre-revenue) |
| **Months 3–4** | First Paying Pune MIDC Pilots | Contact 100 Bhosari/Chakan plants + 10 EHS consultants; close **2 Pilot videos (`₹18K` ea)** + **2 Standard videos (`₹35K` ea)**; collect written testimonials & anonymized clips. | Revenue `₹1.06L` (cash break-even cleared!) |
| **Months 5–8** | Kitbash Library & Retainers | Reuse press/CNC/conveyor `bpy` modules to cut build time to ~13 hrs/video; close **2 Annual Retainers (`₹90K` ea)** + **10 Standard videos**; launch YouTube MR/HI/EN safety shorts. | Revenue `+₹5.30L` (`₹6.36L` cum.) |
| **Months 9–12** | Productized Portal & Export Test | Ship photo-upload intake portal on Cloudflare Pages with fixed archetype menu; run **2–4 Export USD test gigs (`$650–$950`)**; register GST proactively before crossing ₹20L annualized run-rate. | Target run-rate `₹10L–₹18L/yr` |

---

## 9. Source Registry (Accessed 2026-12-26)

| # | Title / Topic | Publisher | Exact URL | Reporting Year / Notes |
| :---: | :--- | :--- | :--- | :--- |
| 1 | India Custom 3D Industrial Safety Animation Cost Benchmarks | Arise 3D | https://arise3d.com/ | 2025/2026 (`₹1.25L–₹4.0L+/min` range) |
| 2 | India 3D Animation Video Cost Breakdown & Voiceover Add-ons | Content Cabinet / EditAtEase | https://contentcabinet.in/ | 2025/2026 (`₹80K–₹2.5L+/min`; VO `₹8K–₹30K`) |
| 3 | Official Udyam MSME Registration Portal & Classification Limits | Ministry of MSME, Govt of India | https://udyamregistration.gov.in | 2026 (₹0 fee; Micro ≤₹2.5 Cr inv / ₹10 Cr turnover) |
| 4 | Official GST Portal & Service Turnover Threshold Rules | GST Council / CBIC India | https://www.gst.gov.in/ | 2026 (₹0 statutory fee; ₹20L service threshold in MH) |
| 5 | Hostinger `.in` Domain Registration & Renewal Pricing | Hostinger India | https://www.hostinger.in/domain-name-search | 2026 (standard renewal ~₹899/yr + 18% GST) |
| 6 | Cloudflare Pages Free Tier Limits & Pricing | Cloudflare | https://pages.cloudflare.com/ | 2026 ($0/mo; unlimited static bandwidth, 500 builds/mo) |
| 7 | Gemini API Terms (Unpaid vs Paid Data Privacy) | Google AI for Developers | https://ai.google.dev/gemini-api/terms | 2026 (Paid billing mandatory for client confidential data) |
| 8 | MSEDCL LT-I Residential Tariff (MERC Case No. 75 of 2025) | MSEDCL / Mahavitaran | https://www.mahadiscom.in/consumer/en/tariff-orders/ | FY 2025–26 & FY 2026–27 |
| 9 | USD to INR Exchange Rate (Late Dec 2026) | Wise | https://wise.com/us/currency-converter/usd-to-inr-rate | Dec 2026 (~₹93/USD used) |
| 10 | Sarvam AI Bulbul TTS Pricing | Sarvam AI | https://www.sarvam.ai/api-pricing | 2026 (Bulbul V4 Flash ₹2/1K chars) |
| 11 | Google Cloud Text-to-Speech Pricing | Google Cloud | https://cloud.google.com/text-to-speech/pricing | 2026 (4M free WaveNet chars/month) |
| 12 | `edge-tts` Non-Commercial / GPL Caveat | GitHub (`rany2/edge-tts`) | https://github.com/rany2/edge-tts | 2026 (Prototyping only) |
