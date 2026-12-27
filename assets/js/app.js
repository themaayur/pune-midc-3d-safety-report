/* ==========================================================================
   Industrial Safety & LOTO 3D Video Studio — Interactive Report Engine
   100% Offline, Zero External Dependencies, Fact-Verified 2026-12-26
   ========================================================================== */
(function () {
  "use strict";

  // --------------------------------------------------------------------------
  // 1. VERIFIED DATASETS
  // --------------------------------------------------------------------------

  const MIDC_DATA = [
    { name: "Bhosari / PCMC", taluka: "Haveli (PCMC)", ro: "RO Pune-I", area: "~1,224 ha (~3,025 ac)", areaTag: "proxy", sectors: "Auto-ancillaries, press shops, forging, machine tools, plastics. Anchors: Tata Motors, Thermax, Force Motors, Century Enka.", units: ">4,000–4,500 units [Proxy]; Emp: Not publicly reported", unitTag: "proxy", priority: "High - Machinery" },
    { name: "Chakan (Phases I–V)", taluka: "Khed, NH-60", ro: "RO Pune-I", area: "~2,700–3,000+ ha", areaTag: "proxy", sectors: "Auto OEMs, EV, heavy eng., packaging. Anchors: VW/Skoda, Mercedes, Mahindra, Bajaj, Tetra Pak, Gestamp, Bosch, ZF, Bridgestone.", units: "750+ units [Proxy]; Base ₹5,780–₹9,730/sq.m", unitTag: "proxy", priority: "High - Machinery" },
    { name: "Talegaon", taluka: "Maval, Expwy", ro: "RO Pune-I", area: "~578–585 ha core", areaTag: "exact", sectors: "Auto, construction eqpt., steel, logistics. Anchors: Hyundai, JCB, L&T, POSCO, Emerson, ESR/KSH parks.", units: "Not publicly reported (Base ₹4,730+/sq.m)", unitTag: "npr", priority: "High - Machinery" },
    { name: "Ranjangaon (5-Star)", taluka: "Shirur, NH-753F", ro: "RO Pune-II", area: "~925 ha (~2,285 ac)", areaTag: "exact", sectors: "White goods, electronics, auto, FMCG. Anchors: LG, Whirlpool, Stellantis/Fiat, Haier, Tata Steel, Carraro, 3M, ITC, Bekaert.", units: "500+ units [Proxy]; Base ₹3,110/sq.m", unitTag: "proxy", priority: "High - Machinery" },
    { name: "Kurkumbh (& Add.)", taluka: "Daund, NH-65", ro: "RO Baramati", area: "~483 ha core", areaTag: "exact", sectors: "APIs, bulk drugs, pharma, specialty chem. Anchors: Cipla (I–III), Emcure, Glenmark Life Sci., Cargill, Champion Organics.", units: "Not publicly reported (~60/20/20 S/M/L [Proxy])", unitTag: "npr", priority: "High - Chemical" },
    { name: "Baramati (Ph I–II)", taluka: "Baramati", ro: "RO Baramati", area: "~800 ha (~1,975–2,000 ac)", areaTag: "exact", sectors: "Dairy/food, 3-wheelers, forging, textiles. Anchors: Schreiber Dynamix, Piaggio, Ferrero, Bharat Forge (100 ac), ISMT.", units: "Not publicly reported", unitTag: "npr", priority: "High - Machinery" },
    { name: "Jejuri & Add. Jejuri", taluka: "Purandar, NH-965", ro: "RO Baramati", area: "~231.75 ha + >1,063 ha exp.", areaTag: "exact", sectors: "Steel rolling, paints, adhesives, pharma. Anchors: Berger Paints, Henkel, Fenix Process, Shalina Labs, Precitech.", units: "Not publicly reported", unitTag: "npr", priority: "High - Chemical" },
    { name: "Shirwal / Khandala / Kesurdi", taluka: "Khandala, Satara (NH-48)", ro: "Other", area: "Not publicly reported", areaTag: "npr", sectors: "Paints, robotics, HV cables, pharma pack. Anchors: Asian Paints, Wipro PARI, Finolex J-Power, Godrej & Boyce, Datwyler, Nipro, KSB.", units: "Not publicly reported", unitTag: "npr", priority: "High - Chemical" },
    { name: "Pirangut (incl. Urawade)", taluka: "Mulshi, NH-753F", ro: "Other", area: "Not publicly reported", areaTag: "npr", sectors: "MSME precision eng., packaging machinery, chem. Anchor: Bobst India (Kasar Amboli).", units: "200+ MSME units [Proxy]", unitTag: "proxy", priority: "High - Chemical" },
    { name: "Hinjewadi (Ph 1–3 IT Park)", taluka: "Mulshi, Pune West", ro: "RO Pune-II", area: "~1,133 ha (~2,800 ac)", areaTag: "exact", sectors: "IT/ITeS, GCCs, software R&D. Anchors: Infosys, TCS, Wipro, Cognizant, Tech Mahindra, Dana Tech.", units: "800+ firms / 4.5–5.0L commuters [Proxy]", unitTag: "proxy", priority: "Low" },
    { name: "Lonavala", taluka: "Maval/Mulshi Hills", ro: "Other", area: "~3,800 ha municipal", areaTag: "exact", sectors: "Tourism, hospitality, confectionery (no major centralized MIDC estate).", units: "Not publicly reported", unitTag: "npr", priority: "Low" },
    { name: "Indapur MIDC", taluka: "Indapur, NH-65", ro: "RO Baramati", area: "~406.5–500 ha + 404 ha exp.", areaTag: "exact", sectors: "General manufacturing, agro-allied, warehousing decentralization zone.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" },
    { name: "Khed City (MIDC / SEZ)", taluka: "Khed (near Chakan)", ro: "RO Pune-I", area: "~1,699 ha (~4,200 ac)", areaTag: "exact", sectors: "Kalyani–MIDC JV township (DTA + SEZ); auto, eng., Gestamp footprint.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" },
    { name: "Sanaswadi", taluka: "Shirur/Haveli, NH-753F", ro: "Other", area: "Parks 7–23+ ha (no monolith)", areaTag: "npr", sectors: "Engineering, electronics, auto-ancillaries, 3PL logistics cluster.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" },
    { name: "Shikrapur", taluka: "Shirur, NH-753F jct.", ro: "Other", area: "Not publicly reported", areaTag: "npr", sectors: "Highway commercial/industrial-logistics node linking Chakan & Ranjangaon.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" },
    { name: "Markal (Alandi–Markal)", taluka: "Khed", ro: "Other", area: "Village 1,883.49 ha (parks 5–50+)", areaTag: "proxy", sectors: "Emerging private industrial estates & warehousing near Chakan/PCMC.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" },
    { name: "Rajgurunagar / Bhor / Junnar", taluka: "Khed / Bhor / Junnar", ro: "Other", area: "Not publicly reported", areaTag: "npr", sectors: "Small-to-medium engineering, supply-chain support & regional zones.", units: "Not publicly reported", unitTag: "npr", priority: "Medium" }
  ];

  // Exact 25 verified competitors from research/competitors_and_positioning.md
  const COMPETITORS = [
    { id: 1, name: "Vision Kraft", tier: "T1", hq: "Pune (Bhosari)", offering: "Industrial film, safety & photography", style: "Live-action", mr: false, mrLabel: "Not itemized (local)", tech: "Live", pricing: "Quote-based", priceType: "quote", gap: "No 3D hazard/LOTO simulation", strengths: "Direct Bhosari Metro proximity; live industrial shoots.", url: "https://www.visionkraft.com", lineage: "", qx: 24, qy: 66 },
    { id: 2, name: "IMEPL", tier: "T1", hq: "Pune & Mumbai", offering: "Corp./HSE films + 2D/3D hybrid", style: "Hybrid live + 2D/3D", mr: false, mrLabel: "Not itemized", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Agency overhead; not modular", strengths: "Tata BlueScope Steel portfolio; Pune + Mumbai offices.", url: "https://imepl.com", lineage: "", qx: 20, qy: 72 },
    { id: 3, name: "Dive Media", tier: "T1", hq: "Pune (Punawale)", offering: "Corporate, safety & HR videos", style: "Live-action", mr: false, mrLabel: "Not itemized", tech: "Live", pricing: "Quote-based", priceType: "quote", gap: "Live-action generalist, no 3D rig", strengths: "Close to PCMC/Wakad corridor.", url: "https://thedivemedia.com", lineage: "", qx: 32, qy: 56 },
    { id: 4, name: "Creative Splash", tier: "T1", hq: "Pune (Prabhat Rd)", offering: "2D/3D industrial & VFX animation", style: "2D/3D industrial", mr: false, mrLabel: "Not itemized", tech: "3D", pricing: "Quote-based (₹10k–75k+ brackets)", priceType: "quote", gap: "Not EHS/LOTO standardized", strengths: "Local Pune 3D studio with approachable inquiry brackets.", url: "https://creativesplash.co.in", lineage: "", qx: 42, qy: 63 },
    { id: 5, name: "Toolbox Studio", tier: "T1", hq: "Pune (Baner)", offering: "Commercial 3D/2D & VFX", style: "Commercial 3D/VFX", mr: false, mrLabel: "Not itemized", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Not safety/EHS specialized", strengths: "Mature Pune 3D/VFX talent pool.", url: "https://www.toolbox-studio.com", lineage: "", qx: 28, qy: 58 },
    { id: 6, name: "Santanu Productions", tier: "T1", hq: "Mumbai & Thane", offering: "EHS/LOTO live + 3D films + dubbing", style: "Live + 3D hybrid", mr: true, mrLabel: "Yes (EN/HI/MR)", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Mumbai base; agency pricing", strengths: "30+ yrs, 3,000+ projects; verified EN/HI/MR LOTO heritage.", url: "https://www.santanu.biz", lineage: "", qx: 30, qy: 78 },
    { id: 7, name: "Green EHS Solutions", tier: "T1", hq: "Maval / Pune", offering: "On-site EHS audits, drills & training", style: "Live instructor", mr: false, mrLabel: "Not itemized (local)", tech: "Live", pricing: "Quote-based", priceType: "quote", gap: "Non-scalable live sessions (ideal partner!)", strengths: "Serves Chakan/Bhosari/Talegaon; statutory audit credibility.", url: "https://greenehssolutions.com", lineage: "High-value channel/referral partner", qx: 19, qy: 38 },
    { id: 8, name: "Arcnic", tier: "T1", hq: "Chh. Sambhajinagar", offering: "3D product viz & ad branding", style: "Photoreal 3D ads", mr: false, mrLabel: "Not itemized", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Ad agency, no EHS/LOTO focus", strengths: "Marathwada local 3D visualization option.", url: "https://arcnic.org", lineage: "", qx: 36, qy: 48 },
    { id: 9, name: "TECH EHS †", tier: "T2", hq: "Surat (+MUM/US)", offering: "EHS SaaS + 3D safety videos + audits", style: "2D/3D industrial", mr: true, mrLabel: "Yes (EN/HI/MR)", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Enterprise suite; non-Pune HQ", strengths: "Combines PTW/LOTO SaaS + audits + multilingual 3D.", url: "https://techehs.com", lineage: "† Shares ASK-EHS co-founding leadership (Udayan Sharma, Rakesh Kansara) with #10 CORE-EHS.", qx: 36, qy: 80 },
    { id: 10, name: "CORE-EHS †", tier: "T2", hq: "Surat", offering: "EHS/ESG + 3D/AR/VR + staffing", style: "Semi-/photoreal 3D", mr: true, mrLabel: "Yes (EN/HI/MR)", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Enterprise scope; Surat HQ", strengths: "Rebranded from ASK-EHS (est. 2006); heavy-eng. references.", url: "https://coreehs.com", lineage: "† Ex ASK-EHS; shares founding leadership with #9 TECH EHS.", qx: 26, qy: 82 },
    { id: 11, name: "Dreamfoot", tier: "T2", hq: "Vadodara (+Pune/MUM)", offering: "Cinematic 3D/SOP/VR (Blender/Maya/UE)", style: "Cinematic 3D + live", mr: false, mrLabel: "EN/HI (MR n/a)", tech: "3D", pricing: "Quote-based (Clutch <$10k)", priceType: "quote", gap: "High-budget corporate positioning", strengths: "Pune Bavdhan office; Siemens, ABB, L&T, 5.0/5 Clutch.", url: "https://dreamfoot.in", lineage: "", qx: 28, qy: 86 },
    { id: 12, name: "Pixverse Media", tier: "T2", hq: "Mehsana / Ahmedabad", offering: "ISO 9001:2015 3D safety & SOP films", style: "Industrial 3D + live", mr: false, mrLabel: "Project-scoped", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Gujarat HQ; no fixed MSME pack", strengths: "ISO 9001:2015 certified safety specialist.", url: "https://pixversemedia.com", lineage: "", qx: 34, qy: 74 },
    { id: 13, name: "EFFE Animation", tier: "T2", hq: "Chennai", offering: "Photoreal 3D CGI, EHS & AR/VR", style: "Photoreal 3D CGI", mr: false, mrLabel: "Project-scoped", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Chennai HQ; enterprise quotes", strengths: "Reliance Industries client proof; CGI + AR/VR breadth.", url: "https://effeanimation.com", lineage: "", qx: 22, qy: 76 },
    { id: 14, name: "Village Talkies", tier: "T2", hq: "Bengaluru (+CHN/US)", offering: "2D/3D explainers & safety videos", style: "2D/3D/whiteboard", mr: false, mrLabel: "Project-scoped", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Generalist marketing agency", strengths: "Wide format menu; India/US/UAE presence.", url: "https://www.villagetalkies.com", lineage: "", qx: 40, qy: 52 },
    { id: 15, name: "Safety Info Pvt. Ltd.", tier: "T2", hq: "Noida (Delhi-NCR)", offering: "Process safety + 3D facility/CAD", style: "Engineering/CAD 3D", mr: false, mrLabel: "Project-scoped", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Process majors; NCR HQ", strengths: "PSM engineering rigor + P&IDs + 3D modeling.", url: "https://www.safetyinfos.com", lineage: "", qx: 20, qy: 84 },
    { id: 16, name: "HSI ‡", tier: "T3", hq: "Frisco, TX (USA)", offering: "EHS SaaS + OSHA video library", style: "Live + motion/anim", mr: false, mrLabel: "EN/ES/FR/DE/PT/TH", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Generic US OSHA; no custom plant", strengths: "Enterprise EHS + Donesafe; G2 ~4.5/5.", url: "https://hsi.com", lineage: "‡ Parent of #17 SafetySkills (acquired Sep 2022 / announced Oct 3, 2022).", qx: 24, qy: 22 },
    { id: 17, name: "SafetySkills ‡", tier: "T3", hq: "Oklahoma City (USA)", offering: "1,000+ EHS courses + LMS (3D scenarios)", style: "Interactive 3D", mr: false, mrLabel: "30+ (MR/HI unverified)", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Generic US OSHA; HSI subsidiary", strengths: "Large interactive 3D catalog + credit Direct model.", url: "https://safetyskills.com", lineage: "‡ Subsidiary of #16 HSI (acquired Sep 2022).", qx: 32, qy: 26 },
    { id: 18, name: "Vector Solutions", tier: "T3", hq: "Tampa, FL (USA)", offering: "Enterprise LMS + EHS library", style: "2D/3D + slides", mr: false, mrLabel: "Human + 40+ AI langs", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Generic courses; enterprise seats", strengths: "Deep enterprise LMS + AI translation.", url: "https://www.vectorsolutions.com", lineage: "", qx: 28, qy: 18 },
    { id: 19, name: "Studio 52", tier: "T3", hq: "Dubai (+UK)", offering: "High-end HSE 2D/3D & live films", style: "Photoreal 3D + live", mr: false, mrLabel: "40+ (incl. HI; MR n/a)", tech: "3D", pricing: "Quote-based (Clutch $5k+ min)", priceType: "quote", gap: "Very high GCC cost ($5k+ min)", strengths: "Est. 1977; Shell, Total, Petrofac, Schlumberger.", url: "https://studio52.tv", lineage: "", qx: 16, qy: 88 },
    { id: 20, name: "Industrial3D", tier: "T3", hq: "Tulsa, OK (USA)", offering: "Oil & gas CAD 3D, VR/AR & forensic", style: "Photoreal CAD 3D", mr: false, mrLabel: "EN-primary", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "US cost; oil & gas niche", strengths: "30 yrs CAD engineering & forensic legal fidelity.", url: "https://industrial3d.com", lineage: "", qx: 12, qy: 92 },
    { id: 21, name: "Moxie Media", tier: "T3", hq: "New Orleans (USA)", offering: "300+ safety courses + offline LMS", style: "HD live + 2D/3D", mr: false, mrLabel: "Course-dependent", tech: "3D", pricing: "Quote-based", priceType: "quote", gap: "Maritime/OSHA niche; no MR/HI", strengths: "Offline LMS portals + HD offshore footage.", url: "https://moxielearning.com", lineage: "", qx: 18, qy: 30 },
    { id: 22, name: "Synthesia", tier: "T3", hq: "London, UK", offering: "AI avatar presenter SaaS", style: "Talking-head avatar", mr: true, mrLabel: "Yes (140+, incl. MR)", tech: "AI", pricing: "$0 / $14–$99+/mo", priceType: "public", gap: "No 3D machines / pinch points", strengths: "Official Marathi/HI/EN dubbing; SCORM (Ent.); G2 ~4.6–4.7/5.", url: "https://www.synthesia.io", lineage: "", qx: 82, qy: 26 },
    { id: 23, name: "HeyGen", tier: "T3", hq: "Los Angeles (USA)", offering: "AI avatar + Translate v2 lip-sync", style: "Talking-head avatar", mr: true, mrLabel: "Yes (175+, incl. MR)", tech: "AI", pricing: "$0 / $24–$149+/mo", priceType: "public", gap: "No 3D machines / LOTO physics", strengths: "4K Avatar 6 Pro, Marathi lip-sync; G2 ~4.8/5.", url: "https://www.heygen.com", lineage: "", qx: 88, qy: 20 },
    { id: 24, name: "Meshy AI", tier: "T3", hq: "Sunnyvale, CA (USA)", offering: "Image/text-to-3D mesh generator", style: "Polygonal AI mesh", mr: false, mrLabel: "N/A (asset tool)", tech: "AI", pricing: "$0 / ~$20–$100/mo", priceType: "public", gap: "Non-CAD artifacts; no rig/video", strengths: "Fast rough props (GLB/FBX/OBJ/STL).", url: "https://www.meshy.ai", lineage: "", qx: 76, qy: 42 },
    { id: 25, name: "Tripo AI", tier: "T3", hq: "Beijing (China)", offering: "Image/text-to-3D mesh generator", style: "Polygonal AI mesh", mr: false, mrLabel: "N/A (asset tool)", tech: "AI", pricing: "$0 / ~$20/mo+", priceType: "public", gap: "Non-CAD artifacts; no rig/video", strengths: "Quad remesh + API drafting for background props.", url: "https://www.tripo3d.ai", lineage: "", qx: 84, qy: 38 }
  ];

  // Lightbox gallery metadata (v4 Cycles OptiX 1080p RTX 3060)
  const GALLERY_ITEMS = [
    { src: "assets/images/style_spectrum.jpg", badge: "AI Conceptual Illustration", badgeClass: "badge-ai", title: "Visual Style Spectrum — Semi-Realistic Sweet Spot", caption: "Illustrates why clean chamfered CAD-like 3D beats clip-art 2D and expensive photoreal CGI for factory safety comprehension.", meta: "Conceptual art direction" },
    { src: "assets/images/loto_pinch_concept.jpg", badge: "AI Conceptual Illustration", badgeClass: "badge-ai", title: "Hydraulic Press Pinch-Point & LOTO Concept", caption: "Mood reference framing pinch-zone danger before LOTO isolation. Not a technical engineering drawing or actual Blender render.", meta: "Storyboard concept" },
    { src: "assets/images/blender_press_render.png", badge: "Actual Blender 4.5 Cycles OptiX Render", badgeClass: "badge-blender", title: "Hero Render — Both Rigged 1.72 m Workers + 2.85 m Press", caption: "Built from industrial_kitbash.blend (1.97 MB) & worker_library.blend (1.82 MB) via Blender 4.5.1 LTS Cycles OptiX + OpenImageDenoise + AgX. Shows Worker_MaintenanceTech, Worker_EHSSupervisor, AO enamel wear & Fresnel pinch-point bounce light.", meta: "1920×1080 • 96 spp • 12.32 s • 2.62 MB" },
    { src: "assets/images/blender_press_loto_frame.png", badge: "Actual Blender 4.5 Cycles OptiX Render", badgeClass: "badge-blender", title: "LOTO Close-Up — Hasp, Padlock, Valve, Gauge & Die Block", caption: "Unobstructed 1080p close-up demonstrating hex-bolt flanges, scissor-jaw LOTO hasp, brass-shackle red padlock, DANGER tag, closed ball valve, green 0-bar pressure gauge, and yellow die safety prop block.", meta: "1920×1080 • 96 spp • 14.10 s • 2.57 MB" },
    { src: "assets/images/pipeline_concept.jpg", badge: "AI Conceptual Illustration", badgeClass: "badge-ai", title: "Photo → Gemini → Blender → Shop-Floor Video Concept", caption: "Editorial diagram showing client photo intake converting into semi-realistic localized safety video.", meta: "Conceptual illustration" },
    { src: "assets/images/blender_worker_story_frame.png", badge: "Actual Blender 4.5 Cycles OptiX Render", badgeClass: "badge-blender", title: "Story Beat — 1.72 m Worker Reaching Pedestal / Pinch Zone", caption: "Mid-action 1080p frame showing articulated Worker_MaintenanceTech approaching control pedestal & light curtain while red pinch-point warning pulses (Stop ≠ Energy Isolation).", meta: "1920×1080 • 96 spp • 15.04 s • 2.75 MB" }
  ];

  // 7-Stage Pipeline Stepper (v2 World Scale + Phase 0 Free API + Cycles OptiX)
  const PIPELINE_STAGES = [
    { num: "01", name: "World-Scale Intake", time: "1.5–2 hrs (site or remote)", cost: "₹0 remote / ~₹800–900 travel", tools: "Tier A/B/C Calibration", desc: "3-tier metric intake (1 unit = 1 m, 1.72 m human anchor): Tier A tape-measured H×W×D + A4/1m marker; Tier B front+side orthographic silhouette refs (--ref-front/--ref-side); Tier C OEM catalog datasheet. Always include REAR view for hidden hydraulic packs.", guardrail: "Missing rear photo = risk of omitting secondary hydraulic/pneumatic energy sources." },
    { num: "02", name: "Gemini Vision → JSON", time: "0.5 hr (prompt + run)", cost: "₹4.60 lean / ₹48.13 buffered", tools: "free-public-test / paid-client", desc: "Phase 0 tests public/synthetic photos via --mode free-public-test (check live RPM/TPM/RPD quotas at aistudio.google.com/rate-limit). Real client photos require --mode paid-client --confirm-paid-billing to generate v2.0.0 schema JSON.", guardrail: "CRITICAL: India unpaid Gemini API allows training/human review. NEVER upload client NDA photos on free tier." },
    { num: "03", name: "Human Spec Review", time: "1.0–1.5 hrs", cost: "Founder labor", tools: "OEM Manual + P&ID", desc: "Verify electrical voltage/kW, max hydraulic bar, accumulator pre-charge, and 1.72 m ergonomic reach heights directly against nameplate & client P&ID before Blender assembly.", guardrail: "Never assume E-Stop or light curtain replaces physical Lockout/Tagout." },
    { num: "04", name: "Blender 4.5 Rigging", time: "3–8 hrs (kitbash reuse!)", cost: "₹0 software + ~₹18 power", tools: "2 Reusable .blend Libraries", desc: "Links machined BMesh parts from industrial_kitbash.blend (1.97 MB — 87 objects, 24 PBR materials) and rigged 1.72 m workers from worker_library.blend (1.82 MB — Operator, MaintenanceTech, EHSSupervisor) to animate 4-camera LOTO stories.", guardrail: "Kitbash & armature reuse across Pack M/L clips cuts effective build time per clip sharply." },
    { num: "05", name: "Cycles OptiX Render", time: "12–15s/1080p • 4.1s/720p fr", cost: "₹24.75 lean / ₹72.65 buf. power", tools: "RTX 3060 OPTIX + OIDN", desc: "Measured v4 RTX 3060 OptiX + OIDN: 1920×1080 96 spp stills in 12.32/15.04/14.10 s; 32s showcase used 192 animated 720p frames (frame_step=4, 16 spp) in 787.14 s (4.100 s/fr). Hybrid loops cut full-sequence time by 60–75%.", guardrail: "MSEDCL FY26–27 LT-I(B) power basis: ₹19.3024/kWh incl. 16% electricity duty." },
    { num: "06", name: "EN / HI / MR TTS & SRT", time: "1.0–1.5 hrs", cost: "₹0 GCP free / ₹10 Sarvam", tools: "Sarvam / GCP (SAPI5 demo)", desc: "Generate time-aligned UTF-8 .srt files and natural shop-floor audio in en-IN, hi-IN, and mr-IN. Offline Windows SAPI5 (Microsoft David Desktop) is included ONLY for English demo previews.", guardrail: "NO edge-tts or SAPI5 in paid deliverables — use Sarvam AI Bulbul, GCP WaveNet, Azure, or Indic Parler-TTS (Apache 2.0)." },
    { num: "07", name: "FFmpeg + QR + Sign-Off", time: "1.0 hr + client review", cost: "₹0 FFmpeg + QA/QR buf.", tools: "build_v4_showcase_mp4.py", desc: "Mux 2s Title Card + 28s 4-camera Cycles story + 2s EHS Disclaimer Card + AAC + UTF-8 mov_text subtitles into faststart MP4 (1.84 MB). Pair with printable pitch/loto_qr_poster.html & written EHS officer approval.", guardrail: "Mandatory disclaimer card on start/end; native Marathi/Hindi check aloud." }
  ];

  // Exact verbatim narration cues from workflow/examples/hydraulic_press_loto.json
  const NARRATION = {
    en: [
      { id: "N1", t: "0.5–11.5s", text: "A 100-ton hydraulic press delivers massive crushing force. Before clearing a jam or servicing dies, never rely on the Stop button or light curtain alone." },
      { id: "N2", t: "12.5–26.5s", text: "Three deadly energy sources stay hidden inside: 415-volt electrical power, 210-bar trapped hydraulic pressure, and gravity pulling down the heavy upper ram." },
      { id: "N3", t: "28.0–42.0s", text: "Step one: notify all nearby operators. Step two: perform a normal shutdown using the control panel. Remember, an E-Stop is NOT energy isolation." },
      { id: "N4", t: "43.0–58.0s", text: "Step three: turn the main electrical disconnect switch to OFF and close the hydraulic supply valve. Step four: snap on a hasp, your personal red padlock, and your completed Danger tag." },
      { id: "N5", t: "59.0–74.0s", text: "Step five: bleed hydraulic pressure until the gauge reads zero bar. Insert rated yellow mechanical die safety blocks squarely before placing hands inside the die space." },
      { id: "N6", t: "75.0–89.0s", text: "Step six: try the start button to verify zero movement, then return it to neutral. One person, one lock, one key — zero energy saves lives." }
    ],
    hi: [
      { id: "N1", t: "0.5–11.5s", text: "100-टन हाइड्रोलिक प्रेस भारी दबाव से काम करती है। जाम हटाने या डाई की मरम्मत से पहले केवल स्टॉप बटन या लाइट कर्टन पर कभी भरोसा न करें।" },
      { id: "N2", t: "12.5–26.5s", text: "इसके अंदर तीन खतरनाक ऊर्जा स्रोत छिपे होते हैं: 415 वोल्ट बिजली, 210 बार हाइड्रोलिक दबाव, और भारी ऊपरी रैम का गुरुत्वाकर्षण बल।" },
      { id: "N3", t: "28.0–42.0s", text: "कदम एक: पास के सभी ऑपरेटरों को सूचित करें। कदम दो: कंट्रोल पैनल से सामान्य शटडाउन करें। याद रखें, इमरजेंसी स्टॉप (E-Stop) ऊर्जा आइसोलेशन नहीं है।" },
      { id: "N4", t: "43.0–58.0s", text: "कदम तीन: मुख्य इलेक्ट्रिकल डिस्कनेक्ट स्विच OFF करें और हाइड्रोलिक सप्लाई वाल्व बंद करें। कदम चार: हैस्प, अपना लाल ताला और 'खतरा — चालू न करें' टैग लगाएं।" },
      { id: "N5", t: "59.0–74.0s", text: "कदम पांच: हाइड्रोलिक प्रेशर तब तक निकालें जब तक गेज शून्य बार न दिखाए। डाई के बीच हाथ डालने से पहले पीला मैकेनिकल सेफ्टी ब्लॉक मजबूती से लगाएं।" },
      { id: "N6", t: "75.0–89.0s", text: "कदम छह: स्टार्ट बटन दबाकर ट्राई-आउट करें कि कोई गति न हो, फिर स्विच को न्यूट्रल पर लाएं। एक व्यक्ति, एक ताला, एक चाबी — शून्य ऊर्जा ही जीवन बचाती है।" }
    ],
    mr: [
      { id: "N1", t: "0.5–11.5s", text: "100-टन हायड्रॉलिक प्रेस अतिशय प्रचंड दाबाने काम करते. जॅम काढण्यापूर्वी किंवा डाय दुरुस्तीपूर्वी फक्त स्टॉप बटण किंवा लाइट कर्टनवर कधीही अवलंबून राहू नका." },
      { id: "N2", t: "12.5–26.5s", text: "यात तीन घातक ऊर्जा स्रोत लपलेले असतात: 415 व्होल्ट वीज, 210 बार हायड्रॉलिक दाब आणि जड वरच्या रॅमचे गुरुत्वाकर्षण." },
      { id: "N3", t: "28.0–42.0s", text: "पायरी एक: जवळच्या सर्व ऑपरेटरना कल्पना द्या. पायरी दोन: कंट्रोल पॅनेलवरून नेहमीच्या पद्धतीने प्रेस बंद करा. लक्षात ठेवा, E-Stop हे ऊर्जा विलगीकरण नाही." },
      { id: "N4", t: "43.0–58.0s", text: "पायरी तीन: मुख्य इलेक्ट्रिकल डिस्कनेक्ट स्विच OFF करा आणि हायड्रॉलिक सप्लाय व्हॉल्व्ह बंद करा. पायरी चार: हॅस्प, तुमचे स्वतःचे लाल कुलूप आणि 'धोका — चालू करू नका' टॅग लावा." },
      { id: "N5", t: "59.0–74.0s", text: "पायरी पाच: गेज शून्य बार दाखवेपर्यंत हायड्रॉलिक दाब रिकामा करा. डायमध्ये हात घालण्यापूर्वी पिवळा मॅकेनिकल सेफ्टी ब्लॉक घट्ट बसवा." },
      { id: "N6", t: "75.0–89.0s", text: "पायरी सहा: कोणतीही हालचाल होत नाही याची खात्री करण्यासाठी स्टार्ट बटण दाबून तपासा, नंतर स्विच न्यूट्रलवर ठेवा. एक व्यक्ती, एक कुलूप, एक किल्ली — शून्य ऊर्जाच जीव वाचवते." }
    ]
  };

  // Curated verified Source Registry across all 5 research docs
  const SOURCE_GROUPS = [
    {
      group: "1. Pune MIDCs, Regulation, Accidents & Census 2011 (research/pune_midc_and_regulation.md)",
      items: [
        { title: "DISH Maharashtra Portal & June 2025 Factory Snapshot (Pune 6,404 / 8,72,502 / 69 MAH)", pub: "mahadish.in", url: "https://mahadish.in/media/front/images/Accident_statitics_june_2025.jpg" },
        { title: "Operationalization of Four Labour Codes incl. OSH&WC Code, 2020 (Nov 21, 2025)", pub: "PIB PRID 2192463", url: "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2192463" },
        { title: "1,040 workers killed, 4,830 hurt in MH factories 2020–2025 (Minister Fundkar)", pub: "Lokmat Times (Dec 2026)", url: "https://www.lokmattimes.com/state/1040-workers-killed-4830-hurt-in-maharashtra-factories-between-2020-2025-minister-fundkar/" },
        { title: "MIDC Official Portal (RO Pune-I, Pune-II, Baramati)", pub: "MIDC India", url: "https://www.midcindia.org" },
        { title: "Final OSH&WC Central Rules G.S.R. 345(E) & MH Draft Rules Status", pub: "PRS / Joist (2026)", url: "https://mahadish.in" },
        { title: "DGFASLI / DGOSH 2022–2024 Fatal Injuries (GJ 188, MH 157, TN 153) & NCRB ADSI", pub: "Parliament / MHA (2022–24)", url: "https://mahadish.in" },
        { title: "ISO Survey 2025 — India 20,722 ISO 45001 Certificates (+46% YoY)", pub: "ISO / IAF CertSearch", url: "https://www.iso.org" },
        { title: "Census 2011 Pune District C-16 & Maharashtra C-17 Language Tables", pub: "Census of India 2011", url: "https://censusindia.gov.in" }
      ]
    },
    {
      group: "2. Online Market, Demand Signals & Export Pricing (research/online_market_and_pricing.md)",
      items: [
        { title: "Global EHS Market: M&M ($8.62B), FBI ($8.64B), GVR ($55.5B), IMARC ($91.1B)", pub: "Syndicated Reports (2025–26)", url: "https://www.marketsandmarkets.com" },
        { title: "India & Global 3D Animation (GVR 17.5% CAGR India; FBI $32.25B; IMARC Software $16.4B)", pub: "GVR / FBI / IMARC", url: "https://www.grandviewresearch.com" },
        { title: "Official FBIL Reference FX Rates (24 Dec 2026: ₹92.8311/USD, ₹118.5506/GBP, ₹99.2074/EUR)", pub: "FBIL / MSEI (Dec 2026)", url: "https://www.fbil.org.in" },
        { title: "ASI 2024–25 Mfg Employment (2.10 Cr), Udyam MSMEs (10.26 Cr / 1.27 Cr MH) & PLI", pub: "PIB / MoSPI / MSME", url: "https://udyamregistration.gov.in" },
        { title: "IndiaMART FY26 Results (43M buyers, 8.7M suppliers, ₹1,569 Cr rev)", pub: "IndiaMART IR (2026)", url: "https://investor.indiamart.com/FinancialResultsStatements.aspx" },
        { title: "India 3D Technical & Safety Animation Pricing Benchmarks (₹1.25L–₹4.0L+/min)", pub: "Arise3D / Content Cabinet", url: "https://arise3d.com/" },
        { title: "GeM Government e-Marketplace Portal", pub: "Govt. of India", url: "https://gem.gov.in" },
        { title: "FY26 India EV Sales (2.55M units, +25.02% YoY) & Passenger Cars", pub: "Vahan / EVreporter / JMK", url: "https://evreporter.com" }
      ]
    },
    {
      group: "3. Competitor Websites & Corporate Lineage (research/competitors_and_positioning.md)",
      items: [
        { title: "HSI Acquisition of SafetySkills (Closed Sep 2022, Announced Oct 3, 2022)", pub: "DC Advisory", url: "https://www.dcadvisory.com" },
        { title: "TECH EHS & CORE-EHS (ex ASK-EHS) Leadership Filings & Official Sites", pub: "techehs.com / coreehs.com / ZaubaCorp", url: "https://techehs.com" },
        { title: "Santanu Productions (Mumbai/Thane EHS/LOTO EN/HI/MR)", pub: "santanu.biz", url: "https://www.santanu.biz" },
        { title: "Dreamfoot (Vadodara + Pune Bavdhan 3D/VR) & Clutch 5.0/5", pub: "dreamfoot.in / clutch.co", url: "https://dreamfoot.in" },
        { title: "Green EHS Solutions (Maval/Pune MIDC On-Site Safety Partner)", pub: "greenehssolutions.com", url: "https://greenehssolutions.com" },
        { title: "Studio 52 (Dubai/UK HSE Media) & Industrial3D (Tulsa, OK)", pub: "studio52.tv / industrial3d.com", url: "https://studio52.tv" },
        { title: "Synthesia & HeyGen (Official Marathi AI Avatar SaaS Pricing)", pub: "synthesia.io / heygen.com", url: "https://www.synthesia.io" },
        { title: "Meshy AI & Tripo AI (Image-to-3D Mesh Generators)", pub: "meshy.ai / tripo3d.ai", url: "https://www.meshy.ai" }
      ]
    },
    {
      group: "4. Gemini + Blender 4.5 Technical Workflow (research/gemini_blender_workflow.md)",
      items: [
        { title: "Gemini API Pricing & Free vs Paid Data Privacy Terms (India Caveat)", pub: "Google AI for Developers", url: "https://ai.google.dev/gemini-api/terms" },
        { title: "Gemini API Token Pricing (2.5 Flash & 2027 Std Rates)", pub: "Google AI for Developers", url: "https://ai.google.dev/gemini-api/docs/pricing" },
        { title: "Google Cloud Text-to-Speech Pricing (WaveNet 4M free/mo)", pub: "Google Cloud", url: "https://cloud.google.com/text-to-speech/pricing" },
        { title: "Sarvam AI Bulbul TTS Pricing (V4 Flash ₹2/1K chars)", pub: "Sarvam AI", url: "https://www.sarvam.ai/api-pricing" },
        { title: "Indic Parler-TTS (Apache 2.0) & edge-tts GPL/Non-Commercial Caveat", pub: "Hugging Face / GitHub", url: "https://github.com/rany2/edge-tts" },
        { title: "Blender 4.5 LTS Release Notes (EEVEE Next & Vulkan)", pub: "Blender Foundation", url: "https://www.blender.org/download/releases/4-5/" },
        { title: "OSHA 29 CFR 1910.147 (LOTO 6-Step Energy Control Reference)", pub: "U.S. OSHA", url: "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147" },
        { title: "MSEDCL LT-I Residential Tariff (MERC Case No. 75 of 2025)", pub: "MSEDCL / Mahavitaran", url: "https://www.mahadiscom.in/consumer/en/tariff-orders/" }
      ]
    },
    {
      group: "5. Business Model, Zero-Funding Overhead & Tax (research/business_model_and_gtm.md)",
      items: [
        { title: "Official Udyam MSME Registration Portal (₹0 Govt Fee)", pub: "Ministry of MSME", url: "https://udyamregistration.gov.in" },
        { title: "Official GST Portal & MH ₹20L Service Turnover Threshold", pub: "GST Council / CBIC", url: "https://www.gst.gov.in/" },
        { title: "Cloudflare Pages Free Tier ($0/mo Static Hosting, SSL, 500 builds/mo)", pub: "Cloudflare", url: "https://pages.cloudflare.com/" },
        { title: "Hostinger .in Domain Renewal (~₹899/yr + 18% GST = ₹1,061/yr)", pub: "Hostinger India", url: "https://www.hostinger.in/domain-name-search" }
      ]
    },
    {
      group: "6. v2 Addendum: MSME WTP, Packages, Gemini Free Tier & RTX 3060 Cycles (2026-12-27)",
      items: [
        { title: "S.O. 1364(E) Revised Apr 1, 2025 MSME Limits (Micro ≤₹2.5/10 Cr, Small ≤₹25/100 Cr, Med ≤₹125/500 Cr) [S43–S44]", pub: "Ministry of MSME / PIB", url: "https://msme.gov.in" },
        { title: "Udyam + UAP Size Skew (~99.3% Micro / ~0.62% Small / ~0.05% Med) & Credit Data [S45–S46]", pub: "SIDBI / Sansad.in / PIB", url: "https://sansad.in" },
        { title: "IS 14489:2018 Safety Audit & Pressure Vessel Testing Fee Ranges [S47–S48]", pub: "DGFASLI / MSMEmart / IndiaMART", url: "https://www.msmemart.com" },
        { title: "ISO 45001:2018 MSME Certification & Surveillance Fees [S49–S50]", pub: "iPro / Lakshy / Qualitech", url: "https://www.iso.org" },
        { title: "MSME Sustainable (ZED) Subsidies (80%/60%/50% + ₹10K Reward) [S51]", pub: "Ministry of MSME / PIB", url: "https://zed.msme.gov.in" },
        { title: "Pune / MH Safety Officer Salaries & OSH Code Sec. 103/102 Penalties [S52–S53]", pub: "Naukri / Indeed / Indian Kanoon", url: "https://indiankanoon.org" },
        { title: "India Corporate L&D (~$156/seat) vs ATD State of the Industry ($846–$1,283) [S54–S55]", pub: "ATD (td.org) / Secondary", url: "https://www.td.org" },
        { title: "Shop-Floor QR-Code Safety Microlearning Adoption in Indian Factories [S56]", pub: "Qrelix / AlphaLearn / Mokbuzz", url: "https://www.alphalearn.com" },
        { title: "Gemini API Live Per-Project Free-Tier Rate Limits (RPM / TPM / RPD)", pub: "Google AI Studio", url: "https://aistudio.google.com/rate-limit" },
        { title: "NVIDIA GeForce RTX 3060 12 GB (170 W TDP, OptiX) & RHTC Press Envelope Specs", pub: "NVIDIA / RHTC", url: "https://www.nvidia.com/en-us/geforce/graphics-cards/30-series/rtx-3060-3060ti/" }
      ]
    }
  ];

  // --------------------------------------------------------------------------
  // 2. HELPERS
  // --------------------------------------------------------------------------
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));
  const fmtINR = (n) => "₹" + Math.round(n).toLocaleString("en-IN");
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  function showTooltip(evt, html) {
    const tt = $("#svgTooltip");
    tt.innerHTML = html;
    tt.classList.add("show");
    const pad = 12;
    let x = evt.clientX + pad;
    let y = evt.clientY + pad;
    if (x + 260 > window.innerWidth) x = evt.clientX - 270;
    if (y + 110 > window.innerHeight) y = evt.clientY - 110;
    tt.style.left = x + "px";
    tt.style.top = y + "px";
  }
  function hideTooltip() { $("#svgTooltip").classList.remove("show"); }

  // --------------------------------------------------------------------------
  // 3. TOPBAR, THEME, PROGRESS BAR & ACTIVE NAV
  // --------------------------------------------------------------------------
  const themeBtn = $("#themeToggleBtn");
  const themeLbl = $("#themeLabel");
  function applyTheme(t) {
    document.documentElement.setAttribute("data-theme", t);
    themeLbl.textContent = t === "dark" ? "Light" : "Dark";
    try { localStorage.setItem("safety3d_theme", t); } catch (_) {}
  }
  try {
    const saved = localStorage.getItem("safety3d_theme");
    if (saved === "light" || saved === "dark") applyTheme(saved);
  } catch (_) {}
  themeBtn.addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme") || "dark";
    applyTheme(cur === "dark" ? "light" : "dark");
    renderAllCharts();
  });

  $("#printBtn").addEventListener("click", () => window.print());
  $("#mobileNavBtn").addEventListener("click", () => $("#sidebar").classList.toggle("open"));
  $$(".nav-link").forEach((a) => a.addEventListener("click", () => $("#sidebar").classList.remove("open")));

  window.addEventListener("scroll", () => {
    const h = document.documentElement;
    const pct = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100;
    $("#progressFill").style.width = Math.min(100, Math.max(0, pct)) + "%";
  }, { passive: true });

  const sections = $$(".report-section, #overview");
  if ("IntersectionObserver" in window) {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          const id = e.target.id;
          $$(".nav-link").forEach((l) => l.classList.toggle("active", l.getAttribute("href") === "#" + id));
        }
      });
    }, { rootMargin: "-25% 0px -65% 0px" });
    sections.forEach((s) => obs.observe(s));
  }

  // --------------------------------------------------------------------------
  // 4. SECTION 1: MIDC TABLE & CHARTS
  // --------------------------------------------------------------------------
  function tagBadge(t) {
    if (t === "exact") return '<span class="badge badge-exact">Exact</span>';
    if (t === "proxy") return '<span class="badge badge-proxy">Proxy</span>';
    return '<span class="badge badge-npr">Not publicly reported</span>';
  }
  function priorityBadge(p) {
    if (p === "High - Machinery") return '<span class="badge badge-red">High &bull; LOTO</span>';
    if (p === "High - Chemical") return '<span class="badge badge-proxy">High &bull; Chem</span>';
    if (p === "Low") return '<span class="badge badge-npr">Low Priority</span>';
    return '<span class="badge badge-blue">Medium</span>';
  }

  function renderMIDC() {
    const q = $("#midcSearch").value.trim().toLowerCase();
    const cor = $("#midcCorridorFilter").value;
    const pri = $("#midcPriorityFilter").value;
    const rows = MIDC_DATA.filter((m) => {
      if (cor !== "all" && m.ro !== cor) return false;
      if (pri !== "all" && m.priority !== pri) return false;
      if (q && !(m.name + " " + m.taluka + " " + m.sectors + " " + m.units).toLowerCase().includes(q)) return false;
      return true;
    });
    $("#midcCount").textContent = `${rows.length} estate${rows.length === 1 ? "" : "s"}`;
    $("#midcTableBody").innerHTML = rows.length ? rows.map((m) => `
      <tr class="data-row">
        <td><strong>${esc(m.name)}</strong></td>
        <td>${esc(m.taluka)}<br/><span style="font-size:0.72rem;color:var(--text-muted)">${esc(m.ro)}</span></td>
        <td class="num">${esc(m.area)}<br/>${tagBadge(m.areaTag)}</td>
        <td style="min-width:220px">${esc(m.sectors)}</td>
        <td>${esc(m.units)}<br/>${tagBadge(m.unitTag)}</td>
        <td>${priorityBadge(m.priority)}</td>
      </tr>
    `).join("") : `<tr><td colspan="6" style="text-align:center;color:var(--text-muted);padding:1.25rem">No estates match your filter.</td></tr>`;
  }
  ["midcSearch", "midcCorridorFilter", "midcPriorityFilter"].forEach((id) => $("#" + id).addEventListener("input", renderMIDC));

  function chartColors() {
    const light = document.documentElement.getAttribute("data-theme") === "light";
    return {
      text: light ? "#0F172A" : "#E2E8F0",
      muted: light ? "#64748B" : "#8B98AB",
      grid: light ? "rgba(15,23,42,0.10)" : "rgba(148,163,184,0.14)",
      bg: light ? "#F8FAFC" : "#090D12"
    };
  }

  function renderFatalitiesChart() {
    const c = chartColors();
    const groups = [
      { yr: "2022", dg: 1062, ncrb: 684 },
      { yr: "2023", dg: 1127, ncrb: 670 },
      { yr: "2024", dg: 1131, ncrb: null }
    ];
    const maxV = 1300;
    const w = 340, h = 215, padL = 42, padB = 34, padT = 18, padR = 14;
    const plotW = w - padL - padR, plotH = h - padT - padB;
    let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Fatal factory injuries DGFASLI vs NCRB">`;
    [0, 400, 800, 1200].forEach((v) => {
      const y = padT + plotH - (v / maxV) * plotH;
      svg += `<line x1="${padL}" y1="${y}" x2="${w - padR}" y2="${y}" stroke="${c.grid}" stroke-dasharray="3 3"/>`;
      svg += `<text x="${padL - 6}" y="${y + 4}" text-anchor="end" font-size="10" fill="${c.muted}">${v}</text>`;
    });
    const gw = plotW / groups.length;
    groups.forEach((g, i) => {
      const cx = padL + gw * i + gw / 2;
      const bw = 28;
      const dgH = (g.dg / maxV) * plotH;
      const dgX = g.ncrb !== null ? cx - bw - 3 : cx - bw / 2;
      svg += `<rect class="tip-el" data-tip="<strong>${g.yr} DGFASLI/DGOSH</strong><br/>${g.dg.toLocaleString()} fatal injuries (Factories Act)" x="${dgX}" y="${padT + plotH - dgH}" width="${bw}" height="${dgH}" rx="4" fill="#F59E0B"/>`;
      svg += `<text x="${dgX + bw / 2}" y="${padT + plotH - dgH - 5}" text-anchor="middle" font-size="10" font-weight="700" fill="${c.text}">${g.dg}</text>`;
      if (g.ncrb !== null) {
        const nH = (g.ncrb / maxV) * plotH;
        const nX = cx + 3;
        svg += `<rect class="tip-el" data-tip="<strong>${g.yr} NCRB ADSI</strong><br/>${g.ncrb} police-FIR machine/factory deaths<br/>(Different scope!)" x="${nX}" y="${padT + plotH - nH}" width="${bw}" height="${nH}" rx="4" fill="#64748B"/>`;
        svg += `<text x="${nX + bw / 2}" y="${padT + plotH - nH - 5}" text-anchor="middle" font-size="10" fill="${c.muted}">${g.ncrb}</text>`;
      } else {
        svg += `<text x="${cx}" y="${padT + plotH + 26}" text-anchor="middle" font-size="8.5" fill="${c.muted}">NCRB n/a</text>`;
      }
      svg += `<text x="${cx}" y="${padT + plotH + 14}" text-anchor="middle" font-size="11" font-weight="700" fill="${c.text}">${g.yr}</text>`;
    });
    svg += `</svg>`;
    $("#chartFatalities").innerHTML = svg;
  }

  function renderTopStatesChart() {
    const c = chartColors();
    const data = [
      { label: "Gujarat", val: 188, color: "#64748B" },
      { label: "Maharashtra", val: 157, color: "#DC2626" },
      { label: "Tamil Nadu", val: 153, color: "#64748B" }
    ];
    const w = 340, h = 190, maxV = 220;
    let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="2024 top states fatal injuries">`;
    data.forEach((d, i) => {
      const y = 24 + i * 52;
      const bw = (d.val / maxV) * 195;
      svg += `<text x="12" y="${y + 18}" font-size="11.5" font-weight="${d.label === "Maharashtra" ? "700" : "500"}" fill="${c.text}">${d.label}</text>`;
      svg += `<rect x="100" y="${y + 3}" width="195" height="22" rx="5" fill="${c.grid}"/>`;
      svg += `<rect class="tip-el" data-tip="<strong>${d.label} (2024)</strong><br/>${d.val} fatal registered-factory injuries" x="100" y="${y + 3}" width="${bw}" height="22" rx="5" fill="${d.color}"/>`;
      svg += `<text x="${106 + bw}" y="${y + 18}" font-size="11" font-weight="700" fill="${c.text}">${d.val}</text>`;
    });
    svg += `<text x="12" y="182" font-size="9.5" fill="${c.muted}">Source: DGFASLI/DGOSH 2024 (India total: 1,131)</text></svg>`;
    $("#chartTopStates").innerHTML = svg;
  }

  function renderLanguagesChart() {
    const c = chartColors();
    const data = [
      { label: "Marathi (Pune)", val: 78.17, color: "#14B8A6" },
      { label: "Hindi (Pune)", val: 10.04, color: "#F59E0B" },
      { label: "Other/Urdu/Kan.", val: 11.79, color: "#64748B" },
      { label: "English (MH All)", val: 14.3, color: "#38BDF8" }
    ];
    const w = 340, h = 195;
    let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Census 2011 language shares">`;
    data.forEach((d, i) => {
      const y = 14 + i * 42;
      const bw = (d.val / 100) * 168;
      svg += `<text x="10" y="${y + 16}" font-size="10.8" fill="${c.text}">${d.label}</text>`;
      svg += `<rect x="118" y="${y + 2}" width="168" height="20" rx="5" fill="${c.grid}"/>`;
      svg += `<rect class="tip-el" data-tip="<strong>${d.label}</strong><br/>${d.val}% (Census 2011)" x="118" y="${y + 2}" width="${bw}" height="20" rx="5" fill="${d.color}"/>`;
      svg += `<text x="${292}" y="${y + 16}" font-size="10.5" font-weight="700" fill="${c.text}">${d.val}%</text>`;
    });
    svg += `<text x="10" y="188" font-size="9.5" fill="${c.muted}">Pune C-16 mother tongue • MH C-17 English (1st/2nd/3rd)</text></svg>`;
    $("#chartLanguages").innerHTML = svg;
  }

  // --------------------------------------------------------------------------
  // 5. SECTION 2: MARKET SCOPE SWITCHER CHARTS
  // --------------------------------------------------------------------------
  let activeMarketTab = "ehs";
  function renderMarketChart() {
    const c = chartColors();
    const box = $("#chartMarket");
    const leg = $("#marketChartLegend");

    if (activeMarketTab === "ehs") {
      $("#marketChartTitle").textContent = "Global EHS Market — By Research Firm Scope (USD Billions)";
      $("#marketChartSubtitle").textContent = "10× divergence reflects scope: core tech/software (M&M $8.62B, FBI $8.64B) vs broad consulting/engineering (GVR $55.5B, IMARC $91.1B).";
      const items = [
        { name: "R&M (Software Only)", base: 2.27, fc: 4.02, fcYr: "2030", cagr: "12.17%" },
        { name: "MarketsandMarkets", base: 8.62, fc: 13.97, fcYr: "2032", cagr: "7.0%" },
        { name: "Fortune BI (Core)", base: 8.64, fc: 16.88, fcYr: "2034", cagr: "7.72%" },
        { name: "Grand View (Broad)", base: 55.5, fc: 95.7, fcYr: "2033", cagr: "~7.1%" },
        { name: "IMARC (Widest)", base: 91.1, fc: 168.4, fcYr: "2034", cagr: "6.85%" }
      ];
      const maxV = 180, w = 860, h = 250, padL = 175, padR = 70;
      const plotW = w - padL - padR;
      let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Global EHS market by scope">`;
      [0, 50, 100, 150].forEach((v) => {
        const x = padL + (v / maxV) * plotW;
        svg += `<line x1="${x}" y1="14" x2="${x}" y2="215" stroke="${c.grid}" stroke-dasharray="3 3"/>`;
        svg += `<text x="${x}" y="232" text-anchor="middle" font-size="11" fill="${c.muted}">$${v}B</text>`;
      });
      items.forEach((d, i) => {
        const y = 20 + i * 39;
        const bW = (d.base / maxV) * plotW;
        const fW = (d.fc / maxV) * plotW;
        svg += `<text x="${padL - 10}" y="${y + 18}" text-anchor="end" font-size="12" font-weight="600" fill="${c.text}">${d.name}</text>`;
        svg += `<rect class="tip-el" data-tip="<strong>${d.name}</strong><br/>2025 Base: $${d.base}B<br/>${d.fcYr} Forecast: $${d.fc}B (${d.cagr} CAGR)" x="${padL}" y="${y + 1}" width="${fW}" height="12" rx="3" fill="#14B8A6" opacity="0.88"/>`;
        svg += `<rect class="tip-el" data-tip="<strong>${d.name} (2025)</strong><br/>$${d.base}B base size" x="${padL}" y="${y + 14}" width="${bW}" height="12" rx="3" fill="#F59E0B"/>`;
        svg += `<text x="${padL + fW + 8}" y="${y + 13}" font-size="10.5" font-weight="700" fill="${c.text}">$${d.fc}B (${d.fcYr})</text>`;
        svg += `<text x="${padL + bW + 8}" y="${y + 25}" font-size="9.5" fill="${c.muted}">$${d.base}B (2025)</text>`;
      });
      svg += `</svg>`;
      box.innerHTML = svg;
      leg.innerHTML = `<span class="legend-item"><span class="legend-dot" style="background:#F59E0B"></span>2025 Base Size (USD B)</span><span class="legend-item"><span class="legend-dot" style="background:#14B8A6"></span>Forecast Size (USD B)</span>`;
    } else if (activeMarketTab === "anim") {
      $("#marketChartTitle").textContent = "3D Animation (Global vs India) & Adjacent Training Markets";
      $("#marketChartSubtitle").textContent = "India 3D Animation (17.5% CAGR) grows ~40–42% faster than Global 3D average (12.3%–12.47% CAGR). Never sum overlapping categories.";
      const items = [
        { name: "India 3D Anim (GVR)", val: 1.19, base: "2023: $0.39B", cagr: "17.5%", color: "#14B8A6" },
        { name: "Global 3D Software (IMARC)", val: 36.8, base: "2025: $16.4B", cagr: "9.08%", color: "#64748B" },
        { name: "Workplace Safety (Mordor)", val: 41.28, base: "2025: $21.25B", cagr: "11.58%", color: "#38BDF8" },
        { name: "Global 3D Anim (GVR '30)", val: 51.03, base: "2023: $22.67B", cagr: "12.3%", color: "#F59E0B" },
        { name: "Global 3D Anim (FBI '34)", val: 92.85, base: "2025: $32.25B", cagr: "12.47%", color: "#DC2626" }
      ];
      const maxV = 105, w = 860, h = 240, padL = 205, padR = 115;
      const plotW = w - padL - padR;
      let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="3D Animation global vs India">`;
      [0, 25, 50, 75, 100].forEach((v) => {
        const x = padL + (v / maxV) * plotW;
        svg += `<line x1="${x}" y1="14" x2="${x}" y2="205" stroke="${c.grid}" stroke-dasharray="3 3"/>`;
        svg += `<text x="${x}" y="222" text-anchor="middle" font-size="11" fill="${c.muted}">$${v}B</text>`;
      });
      items.forEach((d, i) => {
        const y = 20 + i * 37;
        const bw = Math.max(8, (d.val / maxV) * plotW);
        svg += `<text x="${padL - 10}" y="${y + 17}" text-anchor="end" font-size="12" font-weight="600" fill="${c.text}">${d.name}</text>`;
        svg += `<rect class="tip-el" data-tip="<strong>${d.name}</strong><br/>${d.base} → $${d.val}B<br/>CAGR: <strong>${d.cagr}</strong>" x="${padL}" y="${y + 2}" width="${bw}" height="22" rx="4" fill="${d.color}"/>`;
        svg += `<text x="${padL + bw + 8}" y="${y + 17}" font-size="11" font-weight="700" fill="${c.text}">$${d.val}B &bull; ${d.cagr} CAGR</text>`;
      });
      svg += `</svg>`;
      box.innerHTML = svg;
      leg.innerHTML = `<span class="legend-item">Note: Global Corporate E-Learning = $104.3B &rarr; $335.0B (2030, 21.7% CAGR); India Corporate E-Learning = ~$2.1B &rarr; $9.8B (2035, ~15% CAGR).</span>`;
    } else {
      $("#marketChartTitle").textContent = "Export Arbitrage: Mid-Tier CAD / Industrial 3D Rate per Minute (FBIL Dec 24, 2026 FX)";
      $("#marketChartSubtitle").textContent = "FX: USD ₹92.8311 | GBP ₹118.5506 | EUR ₹99.2074 (Dec 24) | AED ₹25.0874 (Dec 17). Gross gap 4.0×–8.3× vs India mid-tier CAD ₹1.25L–₹2.50L/min.";
      const items = [
        { name: "IndiaMART Entry (3D Safety)", low: 0.25, high: 0.45, lbl: "₹0.25L–₹0.45L", ratio: "0.2×", color: "#14B8A6" },
        { name: "India Mid-Tier CAD (Base)", low: 1.25, high: 2.50, lbl: "₹1.25L–₹2.50L", ratio: "1.0× base", color: "#F59E0B" },
        { name: "Dubai / UAE (AED 20k–60k)", low: 5.02, high: 15.05, lbl: "₹5.02L–₹15.05L", ratio: "4.0–6.0×", color: "#38BDF8" },
        { name: "USA ($6k–$15k)", low: 5.57, high: 13.92, lbl: "₹5.57L–₹13.92L", ratio: "4.5–5.6×", color: "#DC2626" },
        { name: "Germany / EU (€8k–€20k)", low: 7.94, high: 19.84, lbl: "₹7.94L–₹19.84L", ratio: "6.4–7.9×", color: "#A855F7" },
        { name: "UK (£7k–£17.5k)", low: 8.30, high: 20.75, lbl: "₹8.30L–₹20.75L", ratio: "6.6–8.3×", color: "#F97316" }
      ];
      const maxV = 23, w = 860, h = 258, padL = 215, padR = 135;
      const plotW = w - padL - padR;
      let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Export arbitrage range bars in INR Lakhs per minute">`;
      [0, 5, 10, 15, 20].forEach((v) => {
        const x = padL + (v / maxV) * plotW;
        svg += `<line x1="${x}" y1="14" x2="${x}" y2="225" stroke="${c.grid}" stroke-dasharray="3 3"/>`;
        svg += `<text x="${x}" y="242" text-anchor="middle" font-size="11" fill="${c.muted}">₹${v}L</text>`;
      });
      items.forEach((d, i) => {
        const y = 20 + i * 34;
        const x1 = padL + (d.low / maxV) * plotW;
        const bw = Math.max(8, ((d.high - d.low) / maxV) * plotW);
        svg += `<text x="${padL - 10}" y="${y + 16}" text-anchor="end" font-size="11.5" font-weight="600" fill="${c.text}">${d.name}</text>`;
        svg += `<line x1="${padL}" y1="${y + 11}" x2="${padL + plotW}" y2="${y + 11}" stroke="${c.grid}" stroke-width="1"/>`;
        svg += `<rect class="tip-el" data-tip="<strong>${d.name}</strong><br/>${d.lbl}/min<br/>Gross Ratio: <strong>${d.ratio}</strong>" x="${x1}" y="${y + 3}" width="${bw}" height="16" rx="8" fill="${d.color}"/>`;
        svg += `<text x="${x1 + bw + 8}" y="${y + 15}" font-size="10.5" font-weight="700" fill="${c.text}">${d.lbl} (${d.ratio})</text>`;
      });
      svg += `</svg>`;
      box.innerHTML = svg;
      leg.innerHTML = `<span class="legend-item">Bars show published low–high INR/min range. Realizable export pricing sits between India domestic &amp; local Western quotes after OSHA/HSE/DGUV review &amp; VO overhead.</span>`;
    }
    bindTooltips();
  }

  $$("[data-market-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeMarketTab = btn.dataset.marketTab;
      $$("[data-market-tab]").forEach((b) => b.classList.toggle("active", b === btn));
      renderMarketChart();
    });
  });

  // --------------------------------------------------------------------------
  // 6. SECTION 3: COMPETITOR MATRIX & POSITIONING QUADRANT
  // --------------------------------------------------------------------------
  function renderQuadrant() {
    const c = chartColors();
    const w = 860, h = 390, pad = 54;
    const pw = w - pad * 2, ph = h - pad * 2;
    const mapX = (qx) => pad + (qx / 100) * pw;
    const mapY = (qy) => pad + ph - (qy / 100) * ph;

    let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Qualitative positioning quadrant chart">`;
    // Target wedge highlight
    svg += `<rect x="${mapX(50)}" y="${pad}" width="${pw / 2}" height="${ph / 2}" fill="rgba(20,184,166,0.09)" rx="4"/>`;
    // Axes
    svg += `<rect x="${pad}" y="${pad}" width="${pw}" height="${ph}" fill="none" stroke="${c.grid}" stroke-width="1.2"/>`;
    svg += `<line x1="${mapX(50)}" y1="${pad}" x2="${mapX(50)}" y2="${pad + ph}" stroke="${c.muted}" stroke-dasharray="5 5" opacity="0.6"/>`;
    svg += `<line x1="${pad}" y1="${mapY(50)}" x2="${pad + pw}" y2="${mapY(50)}" stroke="${c.muted}" stroke-dasharray="5 5" opacity="0.6"/>`;
    // Axis Labels
    svg += `<text x="${w / 2}" y="${pad - 20}" text-anchor="middle" font-size="11.5" font-weight="700" fill="${c.text}">▲ HIGH MACHINE / SITE SPECIFICITY (Actual Plant Machines, LOTO, Guards)</text>`;
    svg += `<text x="${w / 2}" y="${h - 14}" text-anchor="middle" font-size="11" fill="${c.muted}">▼ GENERIC / NON-MECHANICAL CONTENT (Off-the-Shelf LMS / Talking-Head Avatars)</text>`;
    svg += `<text x="${pad}" y="${pad - 6}" font-size="10.5" fill="${c.muted}">◄ Slow / Quote-Only / High Cost</text>`;
    svg += `<text x="${pad + pw}" y="${pad - 6}" text-anchor="end" font-size="10.5" fill="#14B8A6" font-weight="700">Fast / Transparent / MSME-Accessible ►</text>`;

    // Competitor dots with clean non-overlapping label offsets
    const labelOffsets = {
      1: [9, 4, "start"], 4: [9, 4, "start"], 6: [-9, 5, "end"], 7: [9, 4, "start"],
      9: [9, -3, "start"], 10: [-9, 10, "end"], 11: [9, -5, "start"],
      16: [9, 4, "start"], 17: [9, 4, "start"], 19: [-9, -5, "end"], 20: [9, -4, "start"],
      22: [-9, 8, "end"], 23: [-9, -3, "end"], 24: [-9, 9, "end"], 25: [-9, -4, "end"]
    };
    COMPETITORS.forEach((comp) => {
      const cx = mapX(comp.qx), cy = mapY(comp.qy);
      const col = comp.tier === "T1" ? "#E59819" : comp.tier === "T2" ? "#38BDF8" : (comp.tech === "AI" ? "#A78BFA" : "#94A3B8");
      svg += `<circle class="tip-el" data-tip="<strong>#${comp.id} ${esc(comp.name)}</strong> (${comp.tier})<br/>${esc(comp.hq)}<br/>Style: ${esc(comp.style)}<br/>Pricing: ${esc(comp.pricing)}" cx="${cx}" cy="${cy}" r="6" fill="${col}" stroke="#0B0F14" stroke-width="1.5" style="cursor:pointer"/>`;
      if (labelOffsets[comp.id]) {
        const [dx, dy, anchor] = labelOffsets[comp.id];
        svg += `<text x="${cx + dx}" y="${cy + dy}" text-anchor="${anchor}" font-size="9.5" fill="${c.text}">${esc(comp.name.replace(/ [†‡]/g, ""))}</text>`;
      }
    });

    // Our target wedge
    const wx = mapX(74), wy = mapY(76);
    svg += `<circle class="tip-el" data-tip="<strong>OUR TARGET WEDGE</strong><br/>Semi-realistic Blender 4.5 + Gemini JSON<br/>Pune MIDC photo capture<br/>EN/HI/MR by default • Fixed MSME ₹" cx="${wx}" cy="${wy}" r="12" fill="rgba(229,152,25,0.18)" stroke="#E59819" stroke-width="2" stroke-dasharray="3 2"/>`;
    svg += `<circle cx="${wx}" cy="${wy}" r="4.5" fill="#E59819"/>`;
    svg += `<text x="${wx}" y="${wy - 18}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2DD4BF">OUR TARGET WEDGE</text>`;
    svg += `<text x="${wx}" y="${wy + 25}" text-anchor="middle" font-size="9" fill="${c.muted}">Blender 4.5 + Pune + EN/HI/MR</text>`;

    svg += `</svg>`;
    $("#chartQuadrant").innerHTML = svg;
  }

  let expandedCompId = null;
  function renderCompetitors() {
    const q = $("#compSearch").value.trim().toLowerCase();
    const tier = $("#compTierFilter").value;
    const mr = $("#compMrFilter").value;
    const tech = $("#compTechFilter").value;
    const pr = $("#compPriceFilter").value;

    const list = COMPETITORS.filter((x) => {
      if (tier !== "all" && x.tier !== tier) return false;
      if (mr === "yes" && !x.mr) return false;
      if (mr === "no" && x.mr) return false;
      if (tech !== "all" && x.tech !== tech) return false;
      if (pr !== "all" && x.priceType !== pr) return false;
      if (q && !(x.name + " " + x.hq + " " + x.offering + " " + x.style + " " + x.gap).toLowerCase().includes(q)) return false;
      return true;
    });
    $("#compCount").textContent = `${list.length} shown`;
    $("#compTableBody").innerHTML = list.length ? list.map((x) => {
      const open = expandedCompId === x.id;
      const tierClass = x.tier === "T1" ? "badge-proxy" : x.tier === "T2" ? "badge-blue" : "badge-npr";
      return `
        <tr class="data-row clickable" data-comp-id="${x.id}">
          <td class="num">${x.id}</td>
          <td><strong>${esc(x.name)}</strong> ${open ? "&#9660;" : "&#9656;"}</td>
          <td><span class="badge ${tierClass}">${x.tier}</span></td>
          <td>${esc(x.hq)}</td>
          <td>${esc(x.style)}</td>
          <td>${x.mr ? '<span class="badge badge-exact">Yes</span>' : '<span style="font-size:0.75rem;color:var(--text-muted)">' + esc(x.mrLabel) + '</span>'}</td>
          <td class="num">${x.priceType === "public" ? '<span class="badge badge-green">' + esc(x.pricing) + '</span>' : esc(x.pricing)}</td>
          <td>${esc(x.gap)}</td>
        </tr>
        ${open ? `
        <tr class="detail-row">
          <td colspan="8">
            <div class="detail-grid">
              <div><h4>Core Offering</h4>${esc(x.offering)}</div>
              <div><h4>Key Strengths</h4>${esc(x.strengths)}</div>
              <div><h4>Language Verification</h4>${esc(x.mrLabel)}</div>
              <div><h4>Official Site &amp; Lineage</h4><a href="${esc(x.url)}" target="_blank" rel="noopener noreferrer">${esc(x.url)}</a>${x.lineage ? `<br/><span style="color:var(--amber)">${esc(x.lineage)}</span>` : ""}</div>
            </div>
          </td>
        </tr>` : ""}
      `;
    }).join("") : `<tr><td colspan="8" style="text-align:center;color:var(--text-muted);padding:1.25rem">No competitors match current filters.</td></tr>`;

    $$("[data-comp-id]").forEach((row) => {
      row.addEventListener("click", () => {
        const id = Number(row.dataset.compId);
        expandedCompId = expandedCompId === id ? null : id;
        renderCompetitors();
      });
    });
  }
  ["compSearch", "compTierFilter", "compMrFilter", "compTechFilter", "compPriceFilter"].forEach((id) => $("#" + id).addEventListener("input", renderCompetitors));

  // --------------------------------------------------------------------------
  // 7. SECTION 4: LIGHTBOX GALLERY
  // --------------------------------------------------------------------------
  let lbIdx = 0;
  function openLightbox(idx) {
    lbIdx = (idx + GALLERY_ITEMS.length) % GALLERY_ITEMS.length;
    const item = GALLERY_ITEMS[lbIdx];
    $("#lbImg").src = item.src;
    $("#lbImg").alt = item.title;
    $("#lbBadge").className = "badge " + item.badgeClass;
    $("#lbBadge").textContent = item.badge;
    $("#lbTitle").textContent = item.title;
    $("#lbCaption").textContent = item.caption;
    $("#lbMeta").textContent = item.meta;
    $("#lightbox").classList.add("open");
  }
  function closeLightbox() { $("#lightbox").classList.remove("open"); }
  $$("[data-lightbox-idx]").forEach((el) => el.addEventListener("click", () => openLightbox(Number(el.dataset.lightboxIdx))));
  $("#lbClose").addEventListener("click", closeLightbox);
  $("#lbPrev").addEventListener("click", () => openLightbox(lbIdx - 1));
  $("#lbNext").addEventListener("click", () => openLightbox(lbIdx + 1));
  $("#lightbox").addEventListener("click", (e) => { if (e.target.id === "lightbox") closeLightbox(); });
  document.addEventListener("keydown", (e) => {
    if (!$("#lightbox").classList.contains("open")) return;
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") openLightbox(lbIdx - 1);
    if (e.key === "ArrowRight") openLightbox(lbIdx + 1);
  });

  // --------------------------------------------------------------------------
  // 8. SECTION 5: PIPELINE STEPPER, NARRATION TABS & COPY BUTTONS
  // --------------------------------------------------------------------------
  let activeStage = 0;
  function renderStepper() {
    $("#stepperRail").innerHTML = PIPELINE_STAGES.map((s, i) => `
      <button type="button" class="step-pill ${i === activeStage ? "active" : ""}" data-stage-idx="${i}">
        <span class="step-pill-num">STAGE ${s.num}</span>
        <span class="step-pill-name">${esc(s.name)}</span>
      </button>
    `).join("");
    const st = PIPELINE_STAGES[activeStage];
    $("#stepDetailPanel").innerHTML = `
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:0.5rem;margin-bottom:0.5rem">
        <h3 style="margin:0;color:var(--text-primary)">Stage ${st.num}: ${esc(st.name)}</h3>
        <div style="display:flex;gap:0.45rem;flex-wrap:wrap">
          <span class="badge badge-blue">Time: ${esc(st.time)}</span>
          <span class="badge badge-exact">Cost: ${esc(st.cost)}</span>
          <span class="badge badge-proxy">${esc(st.tools)}</span>
        </div>
      </div>
      <p style="margin:0 0 0.55rem;font-size:0.86rem;color:var(--text-secondary)">${esc(st.desc)}</p>
      <div style="font-size:0.8rem;color:var(--amber)"><strong>Guardrail:</strong> ${esc(st.guardrail)}</div>
    `;
    $$("[data-stage-idx]").forEach((b) => b.addEventListener("click", () => { activeStage = Number(b.dataset.stageIdx); renderStepper(); }));
  }

  let activeLang = "en";
  function renderNarration() {
    $("#narrationContainer").innerHTML = NARRATION[activeLang].map((seg) => `
      <div style="background:var(--bg-input);border:1px solid var(--border);border-radius:7px;padding:0.55rem 0.7rem">
        <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:0.7rem;color:var(--amber);margin-bottom:0.2rem">
          <strong>${seg.id}</strong><span>${seg.t}</span>
        </div>
        <div style="color:var(--text-primary);line-height:1.45">${esc(seg.text)}</div>
      </div>
    `).join("");
  }
  $$("[data-lang-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeLang = btn.dataset.langTab;
      $$("[data-lang-tab]").forEach((b) => b.classList.toggle("active", b === btn));
      renderNarration();
    });
  });

  $$("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const txt = $("#" + btn.dataset.copy).textContent;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(() => {
          btn.textContent = "Copied!";
          setTimeout(() => { btn.textContent = "Copy"; }, 1400);
        }).catch(() => {});
      }
    });
  });

  // --------------------------------------------------------------------------
  // 9. SECTION 6: UNIT ECONOMICS CALCULATOR (v2 Packages + Uncapped numPrice)
  // --------------------------------------------------------------------------
  let apiMode = "buffered";
  const API_COSTS = { lean: 29.35, buffered: 130.78 };
  const fmtINR2 = (n) => "₹" + Number(n).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const PACKAGE_PRESETS = {
    packS: { price: 12000, clips: 2, travelQa: 380, hours: 6, videos: 24 },
    tierB: { price: 35000, clips: 1, travelQa: 2300, hours: 18, videos: 24 },
    packM: { price: 48000, clips: 3, travelQa: 3500, hours: 22, videos: 16 },
    packL: { price: 145000, clips: 6, travelQa: 9300, hours: 48, videos: 6 },
    export3: { price: 223200, clips: 3, travelQa: 1500, hours: 22, videos: 6 }
  };

  function getTypedPrice() {
    const raw = Number($("#numPrice").value);
    return Number.isFinite(raw) && raw >= 0 ? raw : 0;
  }

  function getTypedClips() {
    const raw = Math.floor(Number($("#numClips").value));
    return Number.isFinite(raw) && raw >= 1 ? raw : 1;
  }

  function updateCalculator() {
    const price = getTypedPrice();
    const clips = getTypedClips();
    const orders = Number($("#slVideos").value);
    const travelQa = Number($("#slTravelQa").value);
    const hours = Number($("#slHours").value);
    const drawMo = Number($("#slDraw").value);
    const overhead = Number($("#slOverhead").value);
    const apiCostPerClip = API_COSTS[apiMode];
    const orderDigitalCost = apiCostPerClip * clips;

    const slMax = Number($("#slPrice").max);
    $("#slPrice").value = Math.min(slMax, Math.max(0, price));
    const slClipsMax = Number($("#slClips").max);
    $("#slClips").value = Math.min(slClipsMax, Math.max(1, clips));

    const perClipPrice = price / clips;
    $("#valPrice").textContent = fmtINR(price) + (price > slMax ? " (custom)" : "");
    $("#valClips").textContent = `${clips} clip${clips === 1 ? "" : "s"} (${fmtINR(perClipPrice)} / clip)`;
    $("#valVideos").textContent = `${orders} order${orders === 1 ? "" : "s"} (${(orders * clips).toLocaleString("en-IN")} videos/yr)`;
    $("#valTravelQa").textContent = fmtINR(travelQa);
    $("#valHours").textContent = `${hours} hrs`;
    $("#valDraw").textContent = `${fmtINR(drawMo)} / mo`;
    $("#valOverhead").textContent = `${fmtINR(overhead)} / yr`;

    const varCost = orderDigitalCost + travelQa;
    const cm = price - varCost;
    const cmPct = price > 0 ? (cm / price) * 100 : 0;
    const hourly = cm / Math.max(1, hours);
    const annualRev = price * orders;
    const annualCM = cm * orders;
    const annualDraw = drawMo * 12;
    const netAfterDraw = annualCM - overhead - annualDraw;
    const cashBE = cm > 0 ? overhead / cm : Infinity;
    const drawBE = cm > 0 ? (annualDraw + overhead) / cm : Infinity;

    $("#outCM").textContent = fmtINR2(cm);
    $("#outCMPct").textContent = `${cmPct.toFixed(1)}% margin • Var cost ${fmtINR2(varCost)} (${clips}×${fmtINR2(apiCostPerClip)} = ${fmtINR2(orderDigitalCost)})`;
    $("#outHourly").textContent = `${fmtINR2(hourly)}/hr`;
    $("#outHoursYear").textContent = `${(orders * hours).toLocaleString("en-IN")} prod hrs/yr (${((orders * hours) / 12).toFixed(0)} hrs/mo)`;
    $("#outCashBE").textContent = isFinite(cashBE) ? `${Math.max(1, Math.ceil(cashBE))} order${Math.ceil(cashBE) === 1 ? "" : "s"}` : "N/A";
    $("#outCashBEExact").textContent = isFinite(cashBE) ? `Exact: ${cashBE.toFixed(2)} orders/yr` : "Negative margin";
    $("#outDrawBE").textContent = isFinite(drawBE) ? `${Math.ceil(drawBE)} orders` : "N/A";
    $("#outDrawBEExact").textContent = isFinite(drawBE) ? `Exact: ${drawBE.toFixed(2)} orders/yr (${(drawBE / 12).toFixed(1)}/mo)` : "Negative margin";

    const netEl = $("#outNetSummary");
    netEl.className = "callout " + (netAfterDraw >= 0 ? "teal" : "red");
    netEl.innerHTML = `<div><strong>Annual Projection (${orders} orders &bull; ${orders * clips} videos):</strong> Gross Rev <strong>${fmtINR2(annualRev)}</strong> &minus; Var Costs <strong>${fmtINR2(varCost * orders)}</strong> &minus; Overhead <strong>${fmtINR2(overhead)}</strong> &minus; Draw <strong>${fmtINR2(annualDraw)}</strong> = <strong>${netAfterDraw >= 0 ? "+" : ""}${fmtINR2(netAfterDraw)}</strong> surplus/deficit.</div>`;

    renderCostStackChart(orderDigitalCost, price);
  }

  function renderCostStackChart(apiCost, yourPrice) {
    const c = chartColors();
    const bars = [
      { label: "Cycles Digital Floor", val: apiCost, display: `₹${apiCost.toFixed(2)}`, color: "#14B8A6" },
      { label: "Your Modeled Price", val: yourPrice, display: fmtINR(yourPrice), color: "#F59E0B" },
      { label: "IndiaMART 3D Mid", val: 35000, display: "₹35,000/min", color: "#64748B" },
      { label: "India Mid-Tier CAD", val: 187500, display: "₹1.88L/min mid", color: "#38BDF8" },
      { label: "USA Mid-Tier Studio", val: 974727, display: "₹9.75L/min mid", color: "#DC2626" }
    ];
    const maxVal = Math.max(1200000, yourPrice * 1.15);
    const maxLog = Math.log10(maxVal);
    const w = 520, h = 158, padL = 148, padR = 100;
    const plotW = w - padL - padR;
    let svg = `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Log-scale cost stack benchmark">`;
    bars.forEach((b, i) => {
      const y = 10 + i * 29;
      const bw = b.val <= 0 ? 4 : Math.max(8, (Math.log10(Math.max(10, b.val)) / maxLog) * plotW);
      svg += `<text x="${padL - 8}" y="${y + 15}" text-anchor="end" font-size="10.5" fill="${c.text}">${b.label}</text>`;
      svg += `<rect x="${padL}" y="${y + 3}" width="${plotW}" height="16" rx="4" fill="${c.grid}"/>`;
      svg += `<rect class="tip-el" data-tip="<strong>${b.label}</strong><br/>${b.display} (log scale)" x="${padL}" y="${y + 3}" width="${bw}" height="16" rx="4" fill="${b.color}"/>`;
      svg += `<text x="${padL + bw + 6}" y="${y + 15}" font-size="10" font-weight="700" fill="${c.text}">${b.display}</text>`;
    });
    svg += `</svg>`;
    $("#chartCostStack").innerHTML = svg;
    bindTooltips();
  }

  // Bi-directional sync between unconstrained #numPrice / #slPrice and #numClips / #slClips
  $("#numPrice").addEventListener("input", () => {
    $$("[data-preset]").forEach((b) => b.classList.remove("active"));
    updateCalculator();
  });
  $("#slPrice").addEventListener("input", () => {
    $("#numPrice").value = $("#slPrice").value;
    $$("[data-preset]").forEach((b) => b.classList.remove("active"));
    updateCalculator();
  });
  $("#numClips").addEventListener("input", () => {
    $$("[data-preset]").forEach((b) => b.classList.remove("active"));
    updateCalculator();
  });
  $("#slClips").addEventListener("input", () => {
    $("#numClips").value = $("#slClips").value;
    $$("[data-preset]").forEach((b) => b.classList.remove("active"));
    updateCalculator();
  });
  ["slVideos", "slTravelQa", "slHours", "slDraw", "slOverhead"].forEach((id) => $("#" + id).addEventListener("input", updateCalculator));

  $$("[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const p = PACKAGE_PRESETS[btn.dataset.preset];
      if (!p) return;
      $$("[data-preset]").forEach((b) => b.classList.toggle("active", b === btn));
      $("#numPrice").value = p.price;
      $("#numClips").value = p.clips;
      $("#slTravelQa").value = p.travelQa;
      $("#slHours").value = p.hours;
      $("#slVideos").value = p.videos;
      updateCalculator();
    });
  });

  $("#apiLeanBtn").addEventListener("click", () => {
    apiMode = "lean";
    $("#apiLeanBtn").classList.add("active");
    $("#apiBufBtn").classList.remove("active");
    updateCalculator();
  });
  $("#apiBufBtn").addEventListener("click", () => {
    apiMode = "buffered";
    $("#apiBufBtn").classList.add("active");
    $("#apiLeanBtn").classList.remove("active");
    updateCalculator();
  });
  $("#resetCalcBtn").addEventListener("click", () => {
    apiMode = "buffered";
    $("#apiBufBtn").classList.add("active");
    $("#apiLeanBtn").classList.remove("active");
    $$("[data-preset]").forEach((b) => b.classList.toggle("active", b.dataset.preset === "tierB"));
    $("#numPrice").value = 35000;
    $("#slPrice").value = 35000;
    $("#numClips").value = 1;
    $("#slClips").value = 1;
    $("#slVideos").value = 24;
    $("#slTravelQa").value = 2300;
    $("#slHours").value = 18;
    $("#slDraw").value = 50000;
    $("#slOverhead").value = 13061;
    updateCalculator();
  });

  // --------------------------------------------------------------------------
  // 10. SECTION 8: SEARCHABLE SOURCE REGISTRY
  // --------------------------------------------------------------------------
  function renderSources(forceOpen) {
    const q = $("#sourceSearch").value.trim().toLowerCase();
    let total = 0;
    const html = SOURCE_GROUPS.map((g, gi) => {
      const items = g.items.filter((it) => !q || (g.group + " " + it.title + " " + it.pub + " " + it.url).toLowerCase().includes(q));
      if (!items.length) return "";
      total += items.length;
      const isOpen = forceOpen === true || Boolean(q) || (forceOpen !== false && gi === 0);
      return `
        <details class="source-group" ${isOpen ? "open" : ""}>
          <summary><span>${esc(g.group)}</span><span class="badge badge-npr">${items.length}</span></summary>
          <div class="source-body">
            ${items.map((it) => `
              <div class="source-item">
                <div>
                  <div class="src-title">${esc(it.title)}</div>
                  <div class="src-meta">${esc(it.pub)} &bull; Accessed 2026-12-26</div>
                </div>
                <a href="${esc(it.url)}" target="_blank" rel="noopener noreferrer" style="font-size:0.76rem;font-family:var(--font-mono)">${esc(it.url)}</a>
              </div>
            `).join("")}
          </div>
        </details>
      `;
    }).join("");
    $("#sourcesContainer").innerHTML = html || `<p style="color:var(--text-muted);font-size:0.86rem">No sources match "${esc(q)}".</p>`;
    $("#sourceCount").textContent = `${total} key source${total === 1 ? "" : "s"}`;
  }
  $("#sourceSearch").addEventListener("input", () => renderSources());
  $("#expandSourcesBtn").addEventListener("click", () => renderSources(true));
  $("#collapseSourcesBtn").addEventListener("click", () => renderSources(false));

  // --------------------------------------------------------------------------
  // 11. SECTION 9: PLAIN-ENGLISH GLOSSARY
  // --------------------------------------------------------------------------
  const GLOSSARY_CAT_LABELS = {
    safety: "Safety & Law",
    market: "Market & Data",
    tech: "AI, 3D & Video",
    business: "Business & Finance"
  };

  const GLOSSARY_ITEMS = [
    // Key essentials first
    { term: "LOTO (Lockout / Tagout)", cat: "safety", key: true, def: "A mandatory safety procedure before anyone cleans, repairs, or puts a hand inside a machine. You LOCK the main power/hydraulic switch OFF with a personal padlock (only you keep the key) and hang a warning TAG ('Danger — Do Not Turn On') so nobody can accidentally start the machine while someone is inside." },
    { term: "FX Rate (Foreign Exchange Note)", cat: "market", key: true, def: "How many Indian Rupees equal 1 USD, EUR, GBP, or AED. Market/export sections use the official Dec 24, 2026 FBIL benchmark (₹92.8311/USD), while the cost calculator rounds it to ₹93.00/USD — only a ₹0.17 (0.18%) difference, noted openly for honesty." },
    { term: "OSH Code 2020", cat: "safety", key: true, def: "India's new unified workplace safety law (Occupational Safety, Health and Working Conditions Code) merging 13 older laws including the Factories Act, 1948. It raised the minimum fine for a fatal lapse from ₹25,000 to ₹5,00,000 and lowered the Safety Officer threshold from 1,000 to 500 workers. Central law is live (Nov 21, 2025); Maharashtra's state rules are still in draft as of Dec 2026." },
    { term: "DGFASLI / DGOSH vs. NCRB ADSI", cat: "safety", key: true, def: "Two separate Indian government agencies that count factory deaths differently. DGFASLI / DGOSH (Labour Ministry) counts deaths reported by registered factories under factory law; NCRB ADSI (National Crime Records Bureau) counts deaths from police FIRs (which can include unregistered workshops). The report separates them so incompatible counts are never mixed." },
    { term: "Buffered 2× 720p Cycles — ₹130.78 / video", cat: "tech", key: true, def: "A safe 'worst-case' measured computer cost for one 90-second, 3-language video (versus Lean Cycles ₹29.35). It budgets 2027 standard Gemini Flash prices (after Dec 31, 2026 intro rates end), 3× AI retries, paid Indian voiceover, and 2× full 720p Cycles OptiX re-renders on the RTX 3060: ₹48.13 Gemini AI + ₹10.00 Sarvam voice + ₹72.65 electricity." },

    // Safety, Machines & Regulations
    { term: "MIDC", cat: "safety", def: "Maharashtra Industrial Development Corporation — government-built industrial zones such as Chakan, Bhosari, Talegaon, and Ranjangaon." },
    { term: "RO (Pune-I / Pune-II / Baramati)", cat: "safety", def: "Regional Office — the local MIDC office that manages and allocates plots for a cluster of nearby industrial estates." },
    { term: "DISH Maharashtra", cat: "safety", def: "Directorate of Industrial Safety & Health — the Maharashtra state department that inspects factories, enforces safety laws, and investigates accidents." },
    { term: "MAH Unit", cat: "safety", def: "Major Accident Hazard factory — plants storing large volumes of dangerous chemicals or gases that face stricter safety inspections and rules." },
    { term: "MFR 1963", cat: "safety", def: "Maharashtra Factories Rules, 1963 — the older state-level safety rules that continue to apply until Maharashtra finalizes its new OSH draft rules." },
    { term: "G.S.R. 345(E)", cat: "safety", def: "The official government gazette notice number for India's final central OSH rules notified on May 8, 2026." },
    { term: "EHS / HSE", cat: "safety", def: "Environment, Health & Safety (also written Health, Safety & Environment) — the department responsible for preventing workplace injuries, pollution, and hazards." },
    { term: "OSHA", cat: "safety", def: "The US government's workplace safety regulator — the American equivalent of DISH in India." },
    { term: "ISO 45001", cat: "safety", def: "An international workplace safety management certificate companies earn to prove they follow structured safety practices." },
    { term: "ISO 3864 / 7010", cat: "safety", def: "International safety sign color and icon standards (yellow = warning, red = danger/stop, green = safe condition)." },
    { term: "PTW (Permit to Work)", cat: "safety", def: "Written permission signed by a supervisor before risky jobs like welding, tank entry, or high-voltage maintenance." },
    { term: "PPE", cat: "safety", def: "Personal Protective Equipment — helmets, safety shoes, gloves, goggles, earplugs, and harnesses." },
    { term: "E-Stop (Emergency Stop)", cat: "safety", def: "The big red mushroom button on a machine. It stops motion fast, but does NOT safely isolate electricity or trapped pressure like LOTO does." },
    { term: "Light Curtain", cat: "safety", def: "An invisible grid of infrared safety beams across a machine opening; if a hand breaks a beam, the machine stops." },
    { term: "Pinch Point", cat: "safety", def: "Any gap where two moving machine parts come together and can trap or crush a hand or finger." },
    { term: "Ram / Die / Bolster", cat: "safety", def: "Main parts of a press machine: Ram = heavy moving upper piston; Die = metal mold shaping the part; Bolster = fixed heavy lower base plate." },
    { term: "Hydraulic / Pneumatic / Accumulator", cat: "safety", def: "Hydraulic = pressurized oil; Pneumatic = pressurized air; Accumulator = a tank that traps stored pressure even after power is turned OFF." },
    { term: "Die Safety Block", cat: "safety", def: "A solid yellow metal prop wedged inside the press gap so the heavy upper ram physically cannot drop onto a worker's hands." },
    { term: "P&ID", cat: "safety", def: "Piping & Instrumentation Diagram — a factory blueprint showing pipes, valves, pumps, and pressure gauges." },
    { term: "API (in Pharma)", cat: "safety", def: "Active Pharmaceutical Ingredient — the chemical raw material that makes a medicine work (common in Kurkumbh MIDC). Different from software API below." },
    { term: "Nameplate", cat: "safety", def: "The metal plate bolted onto a machine listing its voltage, power (kW), maximum pressure, and model number." },

    // Market Research & Data Labels
    { term: "CAGR", cat: "market", def: "Compound Annual Growth Rate — the smoothed average yearly percentage growth over a multi-year period." },
    { term: "Base Year / Forecast", cat: "market", def: "Base Year is the starting year measured by a market report (e.g., 2025); Forecast is the projected future size (e.g., 2033)." },
    { term: "Scope-Separated", cat: "market", def: "Keeping different market definitions in separate bars because one firm counts only software ($8.6B) while another counts consulting + engineering ($91.1B)." },
    { term: "Exact / Proxy / Not publicly reported", cat: "market", def: "Exact = directly published official figure; Proxy = closest verified indirect estimate when no official count exists; Not publicly reported = gap left honest instead of guessing." },
    { term: "Export Arbitrage", cat: "market", def: "Selling to US/UK/EU/UAE clients below their local studio rates while still earning roughly 4×–8× more than Indian domestic prices." },
    { term: "ASI", cat: "market", def: "Annual Survey of Industries — India's official yearly survey of registered factory employment and output." },
    { term: "Udyam / UAP / MSME", cat: "market", def: "Micro, Small & Medium Enterprises registered on India's free government portal (udyamregistration.gov.in)." },
    { term: "PLI", cat: "market", def: "Production Linked Incentive — Indian government cash incentives encouraging manufacturers to build electronics, EVs, and components in India." },
    { term: "GeM Portal", cat: "market", def: "Government e-Marketplace (gem.gov.in) — the online procurement portal used by Indian government bodies and PSUs." },
    { term: "E-4W / EV", cat: "market", def: "Electric Four-Wheeler (electric cars/vans) and Electric Vehicle." },
    { term: "Census C-16 / C-17", cat: "market", def: "Official Indian Census tables reporting mother tongue (C-16) and second/third languages like English (C-17)." },
    { term: "FBIL", cat: "market", def: "Financial Benchmarks India Pvt. Ltd. — the official benchmark agency publishing India's daily USD/EUR/GBP/AED exchange rates." },
    { term: "Lineage Disclosure", cat: "market", def: "Flagging when two companies that look separate actually share ownership or founders (e.g., HSI acquired SafetySkills; TECH EHS & CORE-EHS share ASK-EHS founders)." },

    // AI, 3D & Video Tech
    { term: "Gemini API", cat: "tech", def: "Google's AI accessed directly by a script (API = a bridge that lets software send machine photos to Gemini and receive structured answers back)." },
    { term: "Paid Tier / Billing", cat: "tech", def: "Paying Google a few rupees per use instead of the free tier. Important in India because free-tier uploads may be used to train models or reviewed by humans — unsafe for confidential factory photos." },
    { term: "JSON / Schema", cat: "tech", def: "A neat structured blueprint file (JSON) checked against strict rules (Schema) so AI outputs consistent machine parts, hazards, and LOTO steps." },
    { term: "Blender 4.5.1 LTS", cat: "tech", def: "Free, open-source 3D software used to model and animate machines. LTS (Long-Term Support) means the stable edition maintained for years." },
    { term: "bpy", cat: "tech", def: "Blender's built-in Python scripting language — lets our script build the press, lights, guards, and camera automatically." },
    { term: "EEVEE Next", cat: "tech", def: "Blender's fast real-time rendering engine — produces crisp frames in seconds instead of hours." },
    { term: "AgX", cat: "tech", def: "Blender's color-handling setting that keeps bright highlights and dark metal balanced and realistic." },
    { term: "spp (64 spp)", cat: "tech", def: "Samples Per Pixel — how cleanly Blender smooths lighting noise in an image; 64 spp gives sharp, clean visuals." },
    { term: "CAD / Semi-Realistic", cat: "tech", def: "Clean, sharp-edged industrial 3D style (CAD = engineering look) — recognizable like a real factory machine, much faster than movie-grade CGI." },
    { term: "Kitbash", cat: "tech", def: "Reusing pre-built 3D parts (switches, lights, frames, bolts) across new client machines to save hours of work." },
    { term: "Bevel / Chamfer", cat: "tech", def: "Slightly rounding or angling sharp 3D edges so metal catches light realistically instead of looking like flat toy blocks." },
    { term: "TTS (WaveNet / Bulbul / edge-tts)", cat: "tech", def: "Text-to-Speech AI voiceover in English, Hindi, or Marathi. WaveNet (Google) and Bulbul (Sarvam) allow commercial client use; edge-tts is for personal testing only." },
    { term: "SRT / mov_text", cat: "tech", def: "Subtitle formats: .srt is a standalone caption file; mov_text embeds captions directly inside the MP4 video." },
    { term: "UTF-8", cat: "tech", def: "Standard text encoding that displays Marathi and Hindi (Devanagari) script cleanly without garbled boxes." },
    { term: "FFmpeg / H.264 / AAC", cat: "tech", def: "FFmpeg is the free tool that combines visuals, audio, and subtitles into an MP4 using H.264 (video) and AAC (audio) — playable on every phone and WhatsApp." },
    { term: "GPL / Non-Commercial", cat: "tech", def: "A software licensing warning (for edge-tts) meaning it is OK for prototyping/internal checks, not safely licensed for paid client deliverables." },
    { term: "LMS / SCORM", cat: "tech", def: "Learning Management System (company software tracking who watched training videos) and SCORM (the file format LMS platforms require)." },

    // Business & Finance
    { term: "DFY (Done-For-You)", cat: "business", def: "A service model where the client sends photos/info and you deliver the finished video." },
    { term: "Retainer", cat: "business", def: "A recurring annual or monthly contract (e.g., ₹90,000/yr) covering ongoing safety videos and updates." },
    { term: "Tier B (Standard Video)", cat: "business", def: "The sample mid-range pricing package (₹35,000) used as the default in the Break-Even Calculator." },
    { term: "Contribution Margin (CM)", cat: "business", def: "Money left from one video after paying direct per-video costs (AI, voiceover, power, travel/QA). Example: ₹35,000 − ₹2,422 = ₹32,578 (93.1%)." },
    { term: "Fixed Cash Overhead", cat: "business", def: "Yearly bills you pay even if you sell zero videos (domain, minimal tools: ₹7,061–₹13,061/yr)." },
    { term: "Break-Even", cat: "business", def: "How many videos you must sell to cover costs: 1 video covers yearly bills; ~19 videos/yr covers bills plus ₹50,000/month personal income." },
    { term: "Founder Draw", cat: "business", def: "The monthly personal salary you take home from the business." },
    { term: "GST / GSTIN / ITC", cat: "business", def: "India's Goods & Services Tax (mandatory registration above ₹20L/yr for services in Maharashtra), tax ID (GSTIN), and Input Tax Credit (ITC) large buyers claim back." },
    { term: "NDA", cat: "business", def: "Non-Disclosure Agreement — a written contract promising to keep a client's machine photos and accident records confidential." },
    { term: "Logarithmic Scale", cat: "business", def: "A compressed chart axis used when comparing tiny numbers (₹29–₹131) alongside huge numbers (₹9,75,000) so both bars stay visible on one screen." },
    { term: "Cycles", cat: "tech", key: true, def: "Blender's path-tracing rendering engine that simulates real light bounces and crisp shadows for industrial-grade 3D visuals." },
    { term: "OptiX", cat: "tech", def: "NVIDIA's hardware ray-tracing backend for RTX GPUs (like our RTX 3060) that speeds up Cycles rendering dramatically." },
    { term: "OpenImageDenoise (OIDN)", cat: "tech", def: "Intel's AI denoiser built into Blender that wipes grain out of low-sample Cycles frames so renders stay clean in seconds." },
    { term: "World Scale (1m)", cat: "tech", def: "Modeling every machine and worker at exact real-world metric dimensions (1 Blender unit = 1 meter, e.g., 2.85 m press next to 1.72 m adult worker)." },
    { term: "Silhouette Reference", cat: "tech", def: "Loading straight-on front and side machine photos as background planes inside Blender so the 3D frame matches real proportions." },
    { term: "Phase 0 Free API Mode", cat: "tech", key: true, def: "Using Gemini's free tier strictly for public OEM catalogs or synthetic test photos (--mode free-public-test) before touching confidential client NDA files." },
    { term: "Pack S / M / L", cat: "business", key: true, def: "Size-tiered combo packages replacing single-video pricing: Pack S ₹12K (Micro shops), Pack M ₹48K (Medium plants, 3 clips EN/HI/MR), Pack L ₹1.45L (Large/OEM suite)." },
    { term: "IS 14489:2018", cat: "safety", def: "India's Code of Practice for Occupational Safety & Health Audit — small units pay ~₹18k–₹50k, medium ~₹50k–₹1.5L, large/MAH ₹1L–₹3L+." },
    { term: "ZED Scheme", cat: "business", def: "Ministry of MSME Zero Defect Zero Effect certification offering 80% subsidy for Micro, 60% for Small, and 50% for Medium firms (+₹10K reward)." }
  ];

  let activeGlossaryCat = "all";
  function renderGlossary() {
    const q = $("#glossarySearch").value.trim().toLowerCase();
    const list = GLOSSARY_ITEMS.filter((it) => {
      if (activeGlossaryCat === "key" && !it.key) return false;
      if (activeGlossaryCat !== "all" && activeGlossaryCat !== "key" && it.cat !== activeGlossaryCat) return false;
      if (q && !(it.term + " " + it.def + " " + GLOSSARY_CAT_LABELS[it.cat]).toLowerCase().includes(q)) return false;
      return true;
    });
    $("#glossaryCount").textContent = `${list.length} term${list.length === 1 ? "" : "s"}`;
    $("#glossaryContainer").innerHTML = list.length ? list.map((it) => `
      <article class="glossary-card ${it.key ? "is-key" : ""}">
        <div class="glossary-head">
          <span class="glossary-term">${esc(it.term)}</span>
          <span class="badge ${it.key ? "badge-proxy" : "badge-npr"}">${esc(GLOSSARY_CAT_LABELS[it.cat])}</span>
        </div>
        <p class="glossary-def">${esc(it.def)}</p>
      </article>
    `).join("") : `<p style="color:var(--text-muted);font-size:0.86rem">No glossary terms match "${esc(q)}".</p>`;
  }

  $$("[data-glossary-tab]").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeGlossaryCat = btn.dataset.glossaryTab;
      $$("[data-glossary-tab]").forEach((b) => b.classList.toggle("active", b === btn));
      renderGlossary();
    });
  });
  $("#glossarySearch").addEventListener("input", renderGlossary);

  // --------------------------------------------------------------------------
  // 12. TOOLTIPS & INIT
  // --------------------------------------------------------------------------
  function bindTooltips() {
    $$(".tip-el").forEach((el) => {
      if (el.dataset.bound) return;
      el.dataset.bound = "1";
      el.addEventListener("mousemove", (e) => showTooltip(e, el.dataset.tip));
      el.addEventListener("mouseleave", hideTooltip);
    });
  }

  function renderAllCharts() {
    renderFatalitiesChart();
    renderTopStatesChart();
    renderLanguagesChart();
    renderMarketChart();
    renderQuadrant();
    updateCalculator();
    bindTooltips();
  }

  renderMIDC();
  renderCompetitors();
  renderStepper();
  renderNarration();
  renderSources();
  renderGlossary();
  renderAllCharts();
})();
