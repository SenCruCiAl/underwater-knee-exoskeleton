# Commercial market landscape: knee and lower-limb exoskeletons (medical, industrial, consumer/sport), as of 2026-12-04

Scope note: these notes put the Wu et al. 2025 underwater knee exoskeleton (IEEE T-RO 41:6364-6381, doi 10.1109/TRO.2025.3621405) alongside real products. "(mfr)" means a manufacturer claim. "(indep.)" means a third-party or peer-reviewed measurement. "(older)" means released before 2023. Spec numbers from aggregators that disagree are given as ranges, with every source listed.

---

## Q1. Which knee or knee-including exoskeletons are on sale or announced in 2023-2026, and what are their specs and prices?

### Takeaway
As of late 2026 the only knee-powered consumer products you can buy are the Dnsys Z1 (2025, about US$1,049-1,499) and the Hypershell Halo (hip and knee, four motors, US$2,299, pre-order since IFA 2026 with shipping from late November). Skip/Arc'teryx MO/GO, the best-known knee product, is still on a US$99-deposit pre-order at US$4,999 and has slipped to a Summer 2027 ship date. The consumer market is dominated by hip devices priced around US$700-2,300 (Hypershell, Dnsys X1, WIRobotics WIM, Ascentiz, VIGX/Kenqing). Medical knee and lower-limb devices cost tens of thousands of dollars and are reimbursement-driven (Medicare K1007 lump sum of about US$91-95k for personal exoskeletons). I found no commercial underwater or diving exoskeleton. The Wu et al. device is a research prototype.

### Cited Findings

#### A. Comparison table (ready to adapt; every row is sourced in the bullets below)

| Product (company, country) | Joint(s) | Actuation | Peak torque / power | Mass | Battery / runtime | Control / sensing | Price (USD) | Regulatory | Launch | Target users |
|---|---|---|---|---|---|---|---|---|---|---|
| **Reference: Wu et al. underwater knee exo (Peking Univ., CN)** | Knee, bilateral | Back-mounted BLDC 312 W, 6:1 planetary, clutch-spring pulley, Bowden cable | 8 N·m rated / 16 N·m peak motor; 0.2 N·m/kg peak assist | ~9 kg | 48 V 2600 mAh Li-ion (~125 Wh, computed) | STM32H743 at 200 Hz, motion sensors + force-based control | n/a (research prototype) | none | 2025 paper | Scuba divers |
| Skip x Arc'teryx MO/GO (Skip, US; Google X spin-out) | Knee, bilateral | Electric motor units clipped onto pants | Not published; "+40% uphill" (mfr, computed) | ~3.0-3.2 kg system (reports vary) | 2 swappable packs; "3+ h" uphill (mfr) | Not disclosed | $4,999 ($99 deposit); earlier $5,000 MSRP / $4,500 early bird | "Not a medical device", not FDA cleared | Announced Aug 2024; ships Summer 2027 | Hikers, consumers |
| Dnsys Z1 (Dnsys, CN) | Knee (single or dual) | Electric motor at knee | 450 W per unit (900 W dual), 225 W single; torque not given in N·m ("50 Nm/kg" mfr) | 680 g per unit; ~1.3-1.4 kg pair | 14.4 V Li-ion; 3 h (single), ~4-5 h (dual), up to 8 h (Pro, 2 Plus batteries) (mfr) | Torque, position, force sensors; AI on dual-core 240 MHz MCU; regen on descents (mfr) | Kickstarter $699/$899/$1,398; retail $1,099/$1,499/$2,298; site sale $1,049 | Consumer, no clearance found | Kickstarter Jul 2025 | Hikers, skiers, stairs |
| Hypershell Halo (Hypershell, CN/HK) | Hip + knee | 4 electric motors ("HyperDrive Pro") | 1,490 W peak; torque not published | 3.2 kg with wearable system, excl. battery (mfr); 2.6 kg elsewhere | 72 Wh removable; up to 20 km (mfr) | AI gait control | $2,299 (pre-order) | Consumer | Unveiled IFA Sept 2026; ships from late Nov 2026 | Hikers, all-terrain |
| Hypershell X Ultra S / X Max S / X Pro S (CN/HK) | Hip (benchmark) | Electric motor | 22 / 22 / 18 N·m max motor torque; 1000 / 1000 / 800 W | ~1.8-2 kg (prior generation; new series lists "wearing weight") | Ultra S: 2 batteries, up to 30 km each; Pro S: 17.5 km | "HyperIntuition" end-to-end AI, TÜV Rheinland-verified; 0.31 s response | $1,999 / $1,499 / $999 | Consumer | May 20, 2026 | Hikers, consumers |
| Hypershell Pro X / Carbon X (2025) | Hip | Electric | 800 W | ~2 kg (Pro X, excl. battery); 1.8 kg (Carbon X) | 72 Wh (5000 mAh) x2; 17.5 km | AI, 10 modes | Launch $1,199 / $1,799 | Consumer | 2025 | Consumers |
| Dnsys X1 (CN) | Hip | Electric | 900 W peak; 40 N·m (reported) | 1.6 kg (mfr); 2.2 kg with battery (one review) | 5-7 h Plus battery; 15 km base range (mfr) | Gait learning, terrain adaptive (mfr) | Lite $689; Carbon $829-889; Carbon Pro $1,899 | Consumer | Kickstarter (c. 2024) | Consumers |
| WIRobotics WIM / WIM S (KR) | Hip | Single actuator | Not published | 1.6 kg (3.5-3.6 lb incl. battery) | 14.4 V 3.35 Ah Li-ion (~48 Wh, computed) | App, assist and resistance modes | ₩2,790,000 (≈$2,094) Korea; premium app ₩9,900/mo | Not stated | Korea 2024; US via Ottobock Nov 2026 | Seniors, walkers |
| Samsung Bot Fit (ex-GEMS Hip) (KR) | Hip | Electric | Not published | Not published | Not published | Not published | Not announced (2023 speculation ₩5-10M) | Not announced | Repeatedly delayed; no confirmed launch found | Fitness, seniors |
| Dephy Sidekick (ex-ExoBoot) (US) | Ankle (benchmark) | Electric, shin-mounted, shoe clip | Not published (research ExoBoot ~30 N·m peak) | 1.4 kg per side incl. battery | ~8 km (5 mi) at Power Level II; 90 min charge | Not disclosed | $4,500 starter pack | "Not a medical device" | CES Jan 2026 | Walkers, hikers |
| Roam Ascend (Roam Robotics, US) | Knee, unilateral | Pneumatic (air-powered) | Not published | Not published | Not published | Not published | $7,000 MSRP without insurance | FDA-registered Class I (mfr wording) | 2021 (older) | Knee OA, instability |
| Roam Elevate / Forge (US) | Knee | Pneumatic | n/a | n/a | n/a | n/a | Not public | n/a | Elevate (older); Forge in USAF trials 2026 | Skiers; military logistics |
| Keeogo / Keeogo+ (B-Temia, CA) | Knee (bilateral, hip-to-shank frame) | 2 electric knee motors | Up to 40 N·m per knee | <10 kg | 39.6 V Li-ion (900 g pack) | Not disclosed | Not public (on request) | FDA 510(k) K201539, Sep 9, 2020 (product code PHL) | 2015 (older) | Stroke rehab, mobility |
| Cyberdyne HAL Single Joint (JP) | Knee or elbow | Single electric motor | Proportional assist; no N·m published | ~1.5 kg | Not disclosed | Bioelectrical (wearer-intent) signals | 3-month rental ¥158,400-191,400 (unverified) | Medical version (JP); lower-limb HAL has JP insurance since 2016 | (older) | Post-op knee, paralysis rehab |
| Ottobock C-Brace (DE) | Knee (KAFO) | Microprocessor-controlled hydraulic (stance/swing), not motor-driven | n/a | Joint unit 1,390 g per side; user max 275 lb | Li-ion, app-controlled | Microprocessor + sensors | ~$75k self-pay (older report); billed HCPCS L2006 | Payer coverage mixed | (older) | Neuromuscular paresis, polio |
| Lifeward ReWalk 7 (IL/US) | Hip + knee | Electric | n/a | n/a | n/a | n/a | No retail price; Medicare K1007 benchmark ~$91-95k | FDA cleared March 2025 | 2025 | SCI, personal use |
| Ekso Indego Personal / EksoNR (US; now Wandercraft) | Hip + knee | Electric | n/a | n/a | n/a | n/a | Medicare K1007 | FDA cleared (personal and rehab) | (older) | SCI, stroke |
| Wandercraft Eve (FR) | Lower limb, self-balancing | Electric | n/a | n/a | n/a | Self-balancing | Not disclosed; Medicare K1007 | FDA 510(k) Aug 2026 | US launch Sept 2026 | SCI wheelchair users (home) |
| noonee Chairless Chair 2.0 (CH) | Knee/leg (wearable seat) | Passive, no battery | n/a; 120 kg max payload | 3.0-3.6 kg | none | none | $2,531 (US store); €2,290 (EU) | n/a | (2.0 redesign; older) | Industrial standing work |
| suitX legX (Ottobock, US/DE) | Knee | Semi-passive, locking knee | n/a | n/a | n/a | n/a | ~$6,000 (older price) | n/a | (older); not in 2025 Ottobock line-up | Industrial squatting |
| Kenqing / VIGX π (CN) | Hip | Electric | Not published | ~1.8 kg | 3-5 h; 6 power levels | AI | Rental ¥60-80 (Mount Tai); VIGX π $1,099, π Plus $1,399 | Consumer | 2025 | Tourists, hikers, seniors |
| Mebotx Xtand (Suzhou, CN) | Hip + knee | 1 hip motor + 1 motor per knee | n/a | n/a | n/a | n/a | n/a | n/a | Shown at CES 2026 | Consumer |
| YRobot POWRKNEE | Knee | Powered (assumed from name) | n/a | n/a | n/a | n/a | n/a | n/a | Shown at CES 2026 | n/a |
| Ascentiz H Pro / H Ultra (CN) | Modular hip + knee (+ shoulder) | Electric | 1,100 W peak (H Ultra, mfr) | n/a | 2 batteries, up to 50 km (mfr) | n/a | $1,299 / $1,699 | Consumer | 2025-26 | Hikers |

#### B. Consumer / sport: knee and knee-including devices

**Skip x Arc'teryx MO/GO**
- Current Skip listing: $99 refundable deposit; "Total price: $4,999"; "Ships to you in Summer 2027"; includes free shipping, a travel case and a 2-year warranty — [Skip MO/GO reserve page](https://www.skipwithjoy.com/reserve/p/style-01-ej5na-hbs9d); confirmed by [Exoskeleton Index, Best Consumer Exoskeletons 2026 (updated Dec 2, 2026)](https://exoskeletonindex.com/best-consumer-exoskeletons/)
- Earlier coverage gave a $5,000 MSRP, a $4,500 early-bird price and shipping in late 2025. Those dates have slipped by about 1.5 years — [GearJunkie](https://gearjunkie.com/apparel/arcteryx-skip-mogo-exoskeleton-pants); [The Manual](https://www.themanual.com/outdoors/arcteryx-motorized-hiking-pants/); [Notebookcheck](https://www.notebookcheck.net/Powered-exoskeleton-hiking-pants-from-Arc-teryx-and-Skip-boost-leg-strength-by-40-reduce-perceived-weight-by-30-lbs.869148.0.html)
- Announced Aug 2024 — [Dezeen, 2024-08-01](https://www.dezeen.com/2024/08/01/mo-go-arcteryx-skip-hiking-trousers/). TIME Best Inventions of 2024 — [TIME](https://time.com/collections/best-inventions-2024/7094544/arcteryx-and-skip-mo-go/)
- Mass: reports range from about 3.0 kg (6.6 lb, incl. batteries) to 3.2 kg for the whole system, with motor units under 2 lb per leg and about 7 lb overall in another report. Battery: two swappable packs in a back pocket, "3+ hour" uphill runtime (mfr) — [New Atlas](https://newatlas.com/technology/skip-arcteryx-powered-pants/); [Dezeen](https://www.dezeen.com/2024/08/01/mo-go-arcteryx-skip-hiking-trousers/); [HiConsumption](https://hiconsumption.com/gear/arcteryx-x-skip-mogo-powered-exoskeleton-pants/); [The Manual](https://www.themanual.com/outdoors/arcteryx-motorized-hiking-pants/)
- Claims (mfr): "up to 40%" boost uphill, footnoted as computed at maximum assistance "from peak biological knee torques" (not measured on users). "Up to 30 pounds lighter" is footnoted as the weight the motors can lift from a standstill. Knees are "gently supported" on descents. No torque in N·m is published. The site says it is "NOT A MEDICAL DEVICE AND HAS NOT YET BEEN CLEARED BY THE FDA". Skip describes itself as a Google X spin-out. Demos carry a $25 fee credited toward a pre-order — [Skip home page](https://www.skipwithjoy.com/)
- An earlier paid trial programme offered 8-hour rentals for $80 on hikes in the western US and Canada — [The Manual](https://www.themanual.com/outdoors/arcteryx-motorized-hiking-pants/)
- Shown at CES 2026 as a knee device — [Exoskeleton Report CES 2026 recap](https://exoskeletonreport.com/2026/01/exoskeleton-related-news-jan-2-jan-10-week-2-2026-report-from-ces-2026/)

**Dnsys Z1 (knee)**
- Kickstarter tiers: Single Joint (225 W motor) $699 pledge / $1,099 retail; Dual Joint (450 W per unit) $899 / $1,499; Dual Joint Pro (titanium) $1,398 / $2,298. Each unit weighs 680 g, about 1.4 kg for the pair. Runtime is up to 5 h per unit, and kinetic energy recovery recharges the batteries on descents. Torque, position and force sensors trigger the motors within 0.01 s. An AI on a dual-core 240 MHz processor recognises walking, running, cycling, jumping, squatting, sitting and standing (all mfr) — [New Atlas, 2025-07-23](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/)
- The Dnsys site lists Z1 mass as 1.28 kg, "1.2 hp; 50 Nm/kg torque" (a non-standard unit, so no usable N·m figure), and 900 W. It claims "up to 50% motion assistance", a 20 kg (44 lb) sustained-lift equivalent and a 35% reduction in peak tibial force (mfr) — [Dnsys X1 vs Z1 page](https://dnsys.ai/pages/dnsys-x1-vs-z1-which-exoskeleton-is-right-for-you)
- Sale price $1,049, regular $1,499 (Dual Joint). Battery is a 14.4 V Li-ion pack. Runtime is 3 h (single), up to 4 h (dual) and up to 8 h (Pro, 2 Plus batteries). Claimed knee-load offload is up to 150 kg (330 lb) (mfr) — [Dnsys Z1 product page](https://dnsys.ai/products/dnsys-z1-exoskeleton-every-step-is-a-leap-forward); [Kickstarter FAQ](https://www.kickstarter.com/projects/dnsys/dnsys-z1-knee-exoskeleton-defy-gravity-go-beyond/faqs)
- Kickstarter is shown as "Funding Successful", "over $2,000,000" — [Kicktraq](https://www.kicktraq.com/projects/dnsys/dnsys-z1-knee-exoskeleton-defy-gravity-go-beyond/). It reportedly passed $1M in under ten days — [Notebookcheck (RU)](https://www.notebookcheck-ru.com/Kolennyi-ehkzoskelet-Dnsys-Z1-uluchshaet-povsednevnuju-podvizhnost.1088498.0.html)
- Independent review: "$1,300 … supports knees but feels heavy" — [Cybernews review](https://cybernews.com/tech/dnsys-z1-exoskeleton-review/). Exoskeleton Index lists it as available "from US$1,099" and notes that its pressure-relief figures are company claims "with limited independent validation" — [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/)

**Hypershell Halo (hip + knee)**
- Unveiled at IFA 2026 as a "full-leg" exoskeleton. Four-motor "HyperDrive Pro" system, up to 1,490 W peak, 17 km/h max assisted speed, removable 72 Wh "PocketVolt" battery, up to 20 km range (mfr). Mass is 3.2 kg (5.7 lb) with the wearable system, excluding battery, on the manufacturer page; other sources give 2.6 kg on a different basis. Price $2,299 on pre-order — [Hypershell newsroom](https://hypershell.tech/en-us/blogs/media-center/hypershell-halo-flagship-full-leg-exoskeleton-built-for-all-terrain-mobility); [Notebookcheck](https://www.notebookcheck.net/Hypershell-Halo-Full-leg-exoskeleton-debuts-with-12-mile-range-and-1-490W-power.1387666.0.html); [Exoskeleton Report product page](https://exoskeletonreport.com/product/hypershell-halo/)
- Pre-order with shipping "from late November" (company), and no independent testing yet — [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/)

**Other knee-including consumer entrants seen at CES 2026**
- Mebotx Intelligent Technology (Suzhou) "Xtand": one motor for the hips plus one motor per knee. YRobot "POWRKNEE": knee. ATDev: a "sit-in-place" knee exo. Ascentiz: modular hip, knee and shoulder. Sumbu S3: listed as hip — [Exoskeleton Report CES 2026 recap](https://exoskeletonreport.com/2026/01/exoskeleton-related-news-jan-2-jan-10-week-2-2026-report-from-ces-2026/)
- Ascentiz H Pro is $1,299 ($1,199 promo) and H Ultra $1,699 ($1,599 promo) — [Exoskeleton Index prices, updated Nov 19, 2026](https://exoskeletonindex.com/exoskeleton-prices/). H Ultra: 1,100 W peak, two batteries, up to 50 km (mfr, "not established in EI hike") — [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/)

#### C. Consumer hip benchmarks (the reference for what consumers pay)

**Hypershell (founded 2021; Hong Kong dateline)**
- 2026 X Series, launched May 20, 2026:
  - X Ultra S: $1,999, up to 1000 W, 22 N·m max motor torque, 25 km/h max pace, up to 30 km per battery, two batteries.
  - X Max S: $1,499, 1000 W, 22 N·m.
  - X Pro S: $999, 800 W, 18 N·m, 17.5 km.
  - Control is "HyperIntuition" end-to-end AI, described as "the world's first TÜV Rheinland-verified end-to-end AI exoskeleton", with 97.5% gait synchronisation and 0.31 s response. The company reports "tens of thousands of units sold across 70+ countries" (mfr).
  - [Hypershell press release, newswire.ca, 2026-05-20](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html)
- The new series lists "wearing weight" instead of the earlier "net weight", so masses across generations are not comparable — [Hypershell product page](https://hypershell.tech/products/hypershell-1-horsepower-everyday-adventure-exoskeleton)
- 2025 Pro X / Carbon X launched at $1,199 / $1,799 — [T3 review](https://www.t3.com/active/outdoor-tech/hypershell-x-series-exoskeleton-review). Pro X is about 2 kg excluding battery, 800 W, 10 modes, and claims to offset 30 kg (mfr) — [New Atlas](https://newatlas.com/outdoor-gear/hypershell-exoskeleton-pro-x/). Batteries are 72 Wh (5000 mAh), two included, 17.5 km range — [Amazon listing](https://www.amazon.com/Hypershell-Carbon-Exoskeleton-MotionEngine-Lightweight/dp/B0DXPYF4LZ); [Gizmodo](https://gizmodo.com/the-hypershell-exoskeleton-is-so-good-at-climbing-cliffs-it-ruined-my-workout-2000580676)
- First Kickstarter: "2,000-plus backers" and $1,026,000 with 6 days left — [GearJunkie](https://gearjunkie.com/news/hypershell-hiking-exoskeleton)

**Dnsys X1 (hip)**
- Lite $689, Carbon $829 or $889 (two official pages disagree) — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/). Carbon Pro $1,899. Specs reported as 900 W peak and 40 N·m. Mass is 1.6 kg (mfr) or 2.2 kg with battery (one review). Plus battery gives 5-7 h — [exoskeleton-tech.com Dnsys review](https://exoskeleton-tech.com/dnsys/); [Dnsys X1 vs Z1 page](https://dnsys.ai/pages/dnsys-x1-vs-z1-which-exoskeleton-is-right-for-you)
- X1 Kickstarter successfully funded — [TrendHunter](https://www.trendhunter.com/trends/dnsys-x1-exoskeleton). Total not captured.

**WIRobotics WIM / WIM S (Korea)**
- WIM launched in Korea in 2024 with 500 units sold there as of Jan 2025. It weighs 1.6 kg, folds to 23 x 6 cm, uses a single actuator, and dons in under 30 s. Assist Mode is claimed to cut "energy consumption by 20%" on level ground, and a 4-week senior usability test claimed a "78% improvement in physical function" (mfr; no n or methods given) — [PR Newswire, 2025-01-07](https://www.prnewswire.com/news-releases/wearable-robotics-leading-company-wirobotics-to-introduce-ultra-lightweight-walking-assistance-wearable-robot-wim-to-the-us-market-302342842.html)
- Spec sheet: 1.6 kg, Li-ion 14.4 V 3.35 Ah — [WIRobotics product page](https://corp.wirobotics.com/en/product/wim). The US site says 3.5 lb including battery — [WIRobotics USA](https://usa.wirobotics.com/)
- Korean price ₩2,790,000 (≈$2,094), plus an optional premium software subscription at ₩9,900/month — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)
- Ottobock (Otto Bock HealthCare LP) signed a distribution and sales agreement on Nov 18 to sell WIM S in the US and Canada — [trading-treff.de](https://trading-treff.de/aktien/ottobock-aktie-vertriebsvereinbarung-mit-wirobotics-unterzeichnet). A secondary source cites about $2,070 retail and about 4,000 units sold globally (unverified) — [BriefGlance](https://briefglance.com/articles/wearable-robotics-go-mainstream-inside-the-ottobock-wirobotics-deal)
- WIM EX, unveiled ahead of CES 2027, claims "33% more torque" and a planned Korea/US launch in H2 2027 — [shattered.io](https://shattered.io/wirobotics-wim-ex-wearable-robot-ces-2027-33-percent-more-torque-dec-1/); [WebDisclosure press release](https://www.webdisclosure.com/press-release/wirobotics-etr-wirobotics-unveils-wim-ex-wearable-robots-for-long-treks-and-demanding-work-dRUKVMr2G06)
- The Verge (independent) praised donning and portability, but found shorter real-world endurance and an unreliable battery indicator — via [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/)

**Samsung Bot Fit (formerly GEMS Hip)**
- Reported as repositioned toward fitness walking on flat ground. Launch was targeted for end-2024 — [KED Global, Oct 2024](https://www.kedglobal.com/newsView/ked202410140011)
- A "Bot Fit Pro" manual was briefly posted on Samsung's site, suggesting an imminent launch. The consumer model is for ages 14+ without walking difficulty — [Korea JoongAng Daily](https://www.koreajoongangdaily.com/business/samsung-drops-hints-about-release-of-robotic-exoskeleton-bot-fit/12387011)
- Korean press reports control-software errors delaying the B2C launch after about 5 years of R&D. Samsung denies that technical errors are blocking the B2C release — [dealsite.co.kr](https://dealsite.co.kr/articles/156845); [dealsite.co.kr](https://dealsite.co.kr/articles/133817)
- Earlier 2023 reports said Q3 2024 production was complete — [SamMobile](https://www.sammobile.com/news/samsung-bot-fit-mass-production-complete-launch-q3-2024/)

**Dephy Sidekick (ankle benchmark; the consumer successor to ExoBoot)**
- Unveiled at CES in Jan 2026 with shipping the same month. $4,500 starter pack, about 1.4 kg per side including battery, about 8 km (5 mi) at Power Level II and about 4.8 km at higher assistance, about 90 min charge. Dephy says it is not a medical device — [Exoskeleton Report product page](https://exoskeletonreport.com/product/exoboot/); [Exoskeleton Index product page](https://exoskeletonindex.com/products/dephy-sidekick/)
- Research ExoBoot torque: about 30 N·m peak plantarflexion (Model 504) — [IEEE RA-L preprint (NSF PAR)](https://par.nsf.gov/servlets/purl/10339662). Average 18-24 N·m (EB60) — [Frontiers Bioeng. Biotech. 2025](https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2025.1533001/full)

**Chinese consumer / tourism (Kenqing / VIGX, ULS, others)**
- Mount Tai rentals: Kenqing Technology (Shenzhen) and Taishan Cultural Tourism Group began a trial on Jan 29, 2025 with 10 units at ¥60-80 per use. The device weighs about 1.8 kg, has 3-5 h battery and 6 power levels. A consumer version was expected below ¥10,000 (not confirmed) — [Global Times, Feb 2025](https://www.globaltimes.cn/page/202502/1327967.shtml); [Sixth Tone](https://www.sixthtone.com/news/1016685); [CNN Travel](https://www.cnn.com/travel/robotic-exoskeleton-hiking-china-intl-hnk/index.html)
- Later standard rate: ¥80 for 3 hours — [People's Daily, 2025-04-16](https://en.people.cn/n3/2025/0416/c90000-20303025.html); [China Minutes, 2025-05-15](https://chinaminutes.com/2025/05/15/exoskeleton-robots-go-viral-in-chinas-scenic-spots/). An elderly-oriented model sells for ¥17,000 (≈$2,334) on Taobao — [Backpacker](https://www.backpacker.com/news-and-events/ai-powered-exoskeletons-helping-older-people-hike-more-kenqing-technology/)
- At CES 2026 Exoskeleton Report listed "VIGS (Kenqing, aka Luban)" showing a single-motor hip exo, and ULS showing "Viatrix" (consumer hip) plus an occupational exo — [Exoskeleton Report CES 2026](https://exoskeletonreport.com/2026/01/exoskeleton-related-news-jan-2-jan-10-week-2-2026-report-from-ces-2026/)
- VIGX prices: π $1,099, π Plus $1,399, Ant-H1 Pro $1,999.99, plus industrial models (Q20 lumbar $2,399, Y20 $4,599). NAVEE EXO S Pro is €1,099 — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)
- RoboCT's GoGo series is described as moving into "consumer-focused daily mobility" — [Grand View Research](https://www.grandviewresearch.com/industry-analysis/exoskeleton-market-report)

#### D. Medical knee / lower-limb devices

**Roam Robotics (US; pneumatic actuation)**
- Ascend: "MSRP $7000 without insurance". The company says it is FDA-registered as a Class I medical device — [ascend.health](https://www.ascend.health/); [Engadget](https://www.engadget.com/the-ascend-is-a-robotic-knee-brace-that-wont-cost-you-an-arm-and-a-leg-180016486.html). Launched in 2021 as a "smart knee" (older) — [Robotics & Automation News, 2021-05-07](https://roboticsandautomationnews.com/2021/05/07/roam-robotics-launches-smart-knee-a-robotic-partial-exoskeleton/43111)
- Air-powered (pneumatic) design — [Robotics 24/7](https://www.robotics247.com/article/roam_robotics_relies_air_flexible_affordable_wearable_robots). Elevate is a ski knee exo with no public price — [Exoskeleton Index company page](https://exoskeletonindex.com/companies/roam-robotics/); [The Robot Report](https://www.therobotreport.com/roam-robotics-12m-skiing-exoskeleton/)
- Military: airmen of the USAF 386th Air Expeditionary Wing trialled the Roam "Forge" for airfield logistics. The trial reported less fatigue and "up to ~40%" productivity gains — [Exoskeleton Report, week 4 2026](https://exoskeletonreport.com/2026/01/exoskeleton-and-wearable-robotics-related-news-jan-18-25-week-4-2026/)

**Keeogo (B-Temia, Canada)**
- FDA 510(k) K201539, decision Sep 9, 2020, product code PHL. "Powered lower extremity exoskeleton; 2 knee motors (up to 40 Nm torque)". Battery is a rechargeable Li-ion at 39.6 V — [FDA 510(k) record via Innolitics](https://fda.innolitics.com/device/K201539)
- Weight under 10 kg, non-self-supported — [J NeuroEng Rehabil 2025](https://link.springer.com/article/10.1186/s12984-025-01867-7). Spec sheet lists a 900 g Li-ion pack — [MedicalExpo spec sheet](https://pdf.medicalexpo.com/pdf/b-temia/keeogo-spec/130194-233792.html). First launched 2015 — [Exoskeleton Report](https://exoskeletonreport.com/product/keeogo/)

**Cyberdyne HAL Single Joint (Japan)**
- Single motor unit for knee or elbow, about 1.5 kg — [Exoskeleton Report HAL Single Joint](https://exoskeletonreport.com/product/hal-single-joint/). Medical version supports intensive knee, elbow and ankle movement driven by the wearer's intent — [Cyberdyne Medical HAL Single Joint](https://cyberdyne.jp/en/products/hal-singlejoint-medical)
- Used after high tibial osteotomy and in knee OA case series — [PMC11165246](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11165246/); [PMC12923294](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12923294/)
- Lower-limb HAL received Japan's first public insurance price for robotic treatment in April 2016 (older) — [Cyberdyne company page](https://cyberdyne.jp/english/company/intro.html). HAL for Medical Use (Lower Limb Type) is listed among FDA-cleared devices — [PMC9618174 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9618174)

**Ottobock C-Brace (Germany)**
- Microprocessor-controlled KAFO. Joint unit 1,390 g per side; maximum body weight 275 lb — [Ottobock C-Brace product page](https://ottobock.com/en-us/product/17KO1000=0_B). Rechargeable Li-ion battery, app-controlled — [BCBS Michigan policy](https://bcbsm.com/amslibs/content/dam/public/mpr/mprsearch/pdf/2132824.pdf)
- Billed under HCPCS L2006. Premera lists it as investigational / not covered — [Premera policy](https://www.premera.com/medicalpolicies/1.04.503.pdf). Anthem covers it conditionally — [Anthem guideline](https://www.anthem.com/dam/medpolicies/abc/active/guidelines/gl_pw_e002530.html). Self-pay was "around $75K" (undated) — [New Mobility](https://newmobility.com/ottobock-c-brace/)

**Lifeward (ReWalk), Ekso / Indego, Wandercraft**
- Medicare treats personal exoskeletons as braces under HCPCS K1007. The April 2024 lump sum was $91,031.93 — [Exoskeleton Report, 2024-04](https://exoskeletonreport.com/2024/04/medicare-sets-reimbursement-rates-for-personal-exoskeletons-a-milestone-for-accessibility/). The 2026 benchmark is $95,081 (not a retail price) — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)
- ReWalk 7 FDA clearance March 2025. An Administrative Law Judge ruled in June 2025 that Medicare must cover ReWalk Personal for one SCI beneficiary — [MassDevice](https://www.massdevice.com/judge-backs-medicare-lifeward-personal-exoskeleton/); [StockTitan](https://www.stocktitan.net/news/LFWD/administrative-law-judge-determines-re-walk-personal-exoskeleton-is-f4jw6cn8j35h.html)
- Medica lists home-use ReWalk Personal and Indego as "investigative and unproven", not covered from 10/01/2025 — [Medica policy PDF](https://partner.medica.com/-/media/documents/provider/coverage-policies/powered-exoskeleton-cp.pdf?la=en&hash=2A008F1B8944017AF49AEEC2E6B5ED95)
- Wandercraft Eve, a self-balancing personal exoskeleton for adults with SCI, received FDA 510(k) clearance in Aug 2026 (one source says Aug 11, 2026). US commercial launch was Sept 2026 via National Seating & Mobility. Price is undisclosed and billing is under K1007 — [New Atlas](https://newatlas.com/robotics/wandercraft-eve-exoskeleton-self-balancing/); [HomeCare](https://www.homecaremag.com/news/wandercraft-receives-fda-clearance-self-balancing-personal-exoskeleton)
- Wandercraft acquired Ekso Bionics, announced Oct 1, 2026, with terms undisclosed. The combined portfolio is Atalante X, EksoNR, Eve and Indego Personal, reaching more than 700 rehabilitation centres — [HIT Consultant, 2026-10-02](https://hitconsultant.net/2026/10/02/wandercraft-acquires-ekso-bionics-robotic-mobility-physical-ai-exoskeleton-continuum/); [HLTH](https://hlth.com/insights/news/wandercraft-acquires-ekso-bionics-to-create-global-medical-exoskeleton-leader)
- Other medical prices: Angel Robotics ANGEL LEGS M20 ₩120M (≈$90k), $85k export; ANGEL SUIT H10 ₩31.5M (≈$23.6k); Marsi Bionics EXPLORER MB €49,900. Chinese hospital tenders: Fourier M4L02L at CNY 1,175,000 per unit (≈$175.7k); ZEPU-AI9 at CNY 545,000-599,800 — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)

#### E. Industrial leg/knee devices and exits
- noonee Chairless Chair 2.0 (passive, no battery): $2,531 on the US store, 3.60 kg net, 120 kg maximum payload, users 150-200 cm — [noonee US product page](https://noonee.com/en-us/products/chairless-chair). €2,290 on the EU store — [noonee EU](https://noonee.com/en). 3.0 kg and about €2,400 per unit — [exoskelette.com](https://www.exoskelette.com/en/exoskeletons/chairless-chair-2-0/)
- suitX legX was about $6,000 (older price) as part of MAX — [BrainXchange](https://brainxchange.com/blog/exoskeletons-get-real-the-ultimate-wearable-technology). Ottobock acquired suitX in Nov 2021 — [Business Wire](https://www.businesswire.com/news/home/20211103005113/en/Ottobock-Acquires-Exoskeleton-Specialist-suitX). The 2025 "SUITX by Ottobock" material lists back and shoulder products (including the battery-powered IX BACK VOLTON) and does not mention legX — [Ottobock exoskeleton media info](https://corporate.ottobock.com/en/media/media-information/exoskeletons)
- German Bionic (Augsburg; back exos such as Apogee) filed for regular insolvency on Nov 17, 2025. It had about 70 staff and had previously raised about €20M (investors included Samsung Catalyst) plus a €15M EIB venture-debt loan in 2022 — [deutsche-startups.de, 2025-11-18](https://www.deutsche-startups.de/2025/11/18/startupticker-german-bionic-libra-xange-stoertebekker/); [Xpert.Digital](https://xpert.digital/en/exoskeleton-star-german-bionic/). It still exhibited and won a health-tech award at CES 2026 — [Exoskeleton Report CES 2026](https://exoskeletonreport.com/2026/01/exoskeleton-related-news-jan-2-jan-10-week-2-2026-report-from-ces-2026/)
- ATOUN (formerly Panasonic ActiveLink; maker of the Model Y and the "+kote") dissolved at the end of April 2022 (older) — [Exoskeleton Report](https://exoskeletonreport.com/2022/04/notice-of-dissolution-of-atoun-inc/)

#### F. Underwater / diving: no commercial products
- The PKU device is described as a research system tested with 6 certified divers in a 50 m pool at 2 m depth. It weighs 9 kg in total. Open-water tests and lighter materials are planned next — [PKU News](https://newsen.pku.edu.cn/news_events/news/research/15306.html); [EurekAlert](https://www.eurekalert.org/news-releases/1106353); [New Atlas](https://newatlas.com/robotics/underwater-exoskeleton-divers/)
- A separate Chinese Academy of Sciences (SIAT) soft hip exosuit, "PEAKED", supports flutter kick, frog kick and underwater walking. It is reported in [EurekAlert release 1150427](https://www.eurekalert.org/news-releases/1150427) and [i-HLS](https://i-hls.com/?p=132424) (attribution between these two pages not verified line by line)

### Inferences
- **Joint torque context.** Wu et al. peak assist of 0.2 N·m/kg is about 15-16 N·m at the knee for a 75-80 kg diver. That is in the same range as consumer hip devices' published "max motor torque" (Hypershell 18-22 N·m; Dnsys X1 about 40 N·m reported) and below Keeogo's 40 N·m per knee. Consumer "motor torque" figures may not be joint torque, so compare with caution.
- **Mass.** At about 9 kg, the underwater device is 3-7 times heavier than consumer knee or hip products (1.3-3.2 kg) and comparable to medical knee orthoses (Keeogo under 10 kg). Buoyancy compensation underwater makes the dry-mass comparison less meaningful. That point should be argued in the paper, not taken from market data.
- **Battery.** 48 V × 2.6 Ah ≈ 125 Wh is larger than the 72 Wh Hypershell and Halo packs and the about 48 Wh WIM pack (14.4 V × 3.35 Ah). Those battery values are computed from the cited specs.
- **Actuation architecture.** The Wu et al. remote (back-mounted) motor with a Bowden cable resembles cable-driven research exosuits more than any commercial knee product. Commercial knee devices use joint-mounted motors (Dnsys Z1, Keeogo, HAL-SJ, Hypershell Halo), pneumatics (Roam), or passive/hydraulic mechanisms (Chairless Chair, C-Brace). No commercial product uses a clutch-spring pulley with a Bowden cable at the knee.
- **Regulatory.** Product code PHL (Keeogo) is the FDA powered-exoskeleton classification, normally Class II under 21 CFR 890.3480. This is from general knowledge and should be checked in the FDA classification database before citing. Consumer devices (Skip, Dephy, Hypershell, Dnsys) avoid medical claims explicitly.
- **Price bands for a table.** Consumer hip: $689-2,299. Consumer knee or hip+knee: $1,049-4,999. Premium US consumer (Dephy, Skip): $4,500-4,999. Clinical knee orthoses: about $7k (Ascend) to about $75k (C-Brace). Personal full lower-limb: about $91-95k (Medicare K1007). Rehab/clinic systems: about $50-176k.

### Gaps
- I found no published joint torque in N·m for Skip MO/GO, Dnsys Z1, Hypershell Halo, Roam Ascend or WIM. Only power (W) or percentages are given.
- I found no current specs for Roam Ascend (mass, battery) or Roam Elevate availability in 2025-2026.
- Samsung Bot Fit: no confirmed launch, price or specs as of Dec 2026.
- Ottobock "ShieldX": no product found under that name. Industrial products found were the suitX backX, legX and shoulderX line and the Paexo line. The current status of legX is unconfirmed.
- Honda Walking Assist and AlterG Bionic Leg: no 2023-2026 information found. Both appear to be legacy (pre-2023) products. Check discontinuation before including them.
- Siyi Intelligence: no information found. Fourier: only rehab-tender prices, no knee-specific product.
- CE / MDR class for consumer products, and NMPA registrations for Chinese medical exos, were not found.
- C-Brace FDA status and an authoritative current L2006 fee (one unverified blog cites $39,537.89) need checking against the CMS DMEPOS fee schedule.
- Final Kickstarter totals and backer counts for Hypershell and Dnsys X1 were not captured.

---

## Q2. What efficacy data exists (metabolic, EMG, other), and how strong is it?

### Takeaway
Almost all commercial efficacy numbers are manufacturer claims, often derived (for example, "+40%" computed from peak biological knee torque) or vendor-commissioned (SGS or TÜV testing paid for by Hypershell). I found no peer-reviewed, independent metabolic or EMG study of any consumer knee or hip exo in 2023-2026. By contrast, the Wu et al. result (-22.7% air, -20.9% quadriceps EMG, n = 6) is peer-reviewed, which is a methodological strength for the paper despite the small n.

### Cited Findings
- **Wu et al. (reference):** air consumption -22.7%, quadriceps activation -20.9%, calf activation -20.6% versus no device. n = 6 certified divers, pool, 2 m depth — [PKU News](https://newsen.pku.edu.cn/news_events/news/research/15306.html); [EurekAlert](https://www.eurekalert.org/news-releases/1106353)
- **Hypershell X Series (M-One Ultra), company press release:** "SGS"-tested oxygen consumption down "up to 39.2%" and heart rate down "up to 42.7%". Muscle load reduction is claimed without a percentage — [newswire.ca, 2026-05-20](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html)
- **Hypershell 2025 white paper:** VO₂ down 20.47% on average during uphill walking (X Ultra), described as SGS-verified but company-published. Reported in search coverage; I could not open the primary white paper — [TechNode Global](https://technode.global/?p=113608) (attribution unverified)
- **Hypershell, independent qualitative tests:** WIRED found it "clearest on inclines, less convincing on flat ground and running" — via [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/). A PopSci reviewer measured changes on themselves (n = 1) — [PopSci](https://www.popsci.com/gear/hypershell-x-ultra-hiking-exoskeleton-review/)
- **Samsung GEMS / Bot Fit:** reported 24% reduction in metabolic cost of walking and 14% faster walking (company research figures, as reported) — [KED Global](https://www.kedglobal.com/newsView/ked202410140011)
- **WIRobotics WIM:** "20%" lower energy consumption in level walking; "78% improvement in physical function" after 4 weeks in seniors. No n or methods given — [PR Newswire](https://www.prnewswire.com/news-releases/wearable-robotics-leading-company-wirobotics-to-introduce-ultra-lightweight-walking-assistance-wearable-robot-wim-to-the-us-market-302342842.html)
- **Dnsys Z1 (mfr):** -35% peak tibial force, "up to 50%" motion assistance — [Dnsys](https://dnsys.ai/pages/dnsys-x1-vs-z1-which-exoskeleton-is-right-for-you). "50%" strength boost and 150 kg knee offload — [New Atlas](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/)
- **Skip MO/GO (mfr):** "+40%" uphill, computed from peak biological knee torques at maximum assistance. "30 lb lighter" is based on what the motors can lift from a standstill. No user study is cited — [Skip](https://www.skipwithjoy.com/)
- **Roam Ascend:** a company-reported knee OA study gave 46% average pain reduction and 67% functional improvement. I found no peer-reviewed publication — [Robotics & Automation News](https://roboticsandautomationnews.com/2021/05/07/roam-robotics-launches-smart-knee-a-robotic-partial-exoskeleton/43111). A San Francisco VA study in veterans has started; no results found — [PR Newswire](https://prnewswire.com/news-releases/roam-robotics-launches-partnership-with-the-san-francisco-va-health-care-system-to-study-the-impact-of-its-robotic-wearable-on-the-veteran-population-301439548.html)
- **Roam Forge (USAF trial):** less fatigue and "up to ~40%" productivity gain (field trial; newsletter report) — [Exoskeleton Report](https://exoskeletonreport.com/2026/01/exoskeleton-and-wearable-robotics-related-news-jan-18-25-week-4-2026/)
- **Dephy ExoBoot (ankle benchmark, research use of commercial hardware):**
  - With a machine-learning variable-speed controller, metabolic expenditure fell by a mean 5.2% versus boots only (n = 3, peer-reviewed IEEE RA-L) — [NSF PAR](https://par.nsf.gov/servlets/purl/10339662)
  - University of Michigan describes the ExoBoot as the first autonomous (untethered) ankle exo to reduce walking energy cost below no-exo — [UMich Neurobionics Lab](https://neurobionics.robotics.umich.edu/research/wearable-robotics/dephy-ankle-exoskeletons/)
  - A US Army DEVCOM ARL study (n = 20) tested about 1 h of loaded rucksack walking with and without the ExoBoot. The article reports no metabolic percentage — [army.mil](https://www.army.mil/article/245400/army_study_looks_at_how_exoskeleton_tech_adapts_to_soldiers)
  - A military pilot RCT citing ankle exos in general gives about 10% (unloaded) and 8% (loaded) metabolic reductions — [PLOS ONE via PMC11761108](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11761108/)
- **Academic comparators (research devices, not products):** a portable hip exo in chronic post-stroke hemiparesis cut net metabolic cost by 18 ± 2% (peer-reviewed). An earlier hip-exo study found no condition beat walking without the device — results surfaced via [NSF PAR](https://par.nsf.gov/servlets/purl/10584374) (attribution between the two studies not verified)

### Inferences
- In a paper table, separate an "evidence level" column into: peer-reviewed (Wu et al.), company-commissioned third-party test (Hypershell SGS/TÜV), company claim or derived figure (Skip, Dnsys, WIM, Samsung), and field anecdote. The underwater device's peer-reviewed EMG and air-consumption data with a no-device comparator is stronger than any consumer claim found, though n = 6 is small.
- The metric types differ: air consumption, VO₂, heart rate, EMG, pain score and "% strength". A single "% reduction" column would mislead, so the metric should be stated per row.

### Gaps
- I found no independent peer-reviewed metabolic or EMG study of Skip MO/GO, Dnsys Z1, Hypershell Halo or Roam Ascend.
- The original Hypershell white paper PDF and the SGS test protocol were not retrieved.
- I found no published metabolic data for the consumer Dephy Sidekick. Only research ExoBoot figures are available (above), and the Army ARL article gives no percentage.

---

## Q3. What do recent market reports say about market size, CAGR and the consumer/sports segment?

### Takeaway
Headline 2025 exoskeleton market estimates range from about US$0.56B to US$4.3B depending on publisher and scope. CAGRs range from 14% to 44%. Every major report says healthcare is the largest end-use segment and lower body is the largest or leading extremity segment. None sizes a consumer or sports segment. ABI Research calls consumer "a minute part" of the market, still largely prototype-stage, even though Hypershell alone claims "tens of thousands" of units sold.

### Cited Findings
- **Grand View Research (published Sept 2026):** $590.0M in 2025 → $694.5M in 2026 → $1,790M in 2033; CAGR 14.5% (2026-2033). Lower body is 40.7% of 2025; healthcare 48.8%; powered 71.4%; mobile 62.6%. North America holds 44.1%, and Asia Pacific is fastest-growing at 18.6% CAGR. Industry is the fastest-growing end use at 17.1% CAGR. No consumer or sports segment — [Grand View Research](https://www.grandviewresearch.com/industry-analysis/exoskeleton-market-report)
- **MarketsandMarkets (May 2025, report SE 5773):** $0.56B in 2025 → $2.03B in 2030, CAGR 29.4%. The same page also states 19.2%, an internal inconsistency. Lower extremities lead; healthcare is the largest vertical; verticals are healthcare, defense, industrial and construction, with no consumer segment — [MarketsandMarkets](https://www.marketsandmarkets.com/Market-Reports/exoskeleton-market-40697797.html)
- **Fortune Business Insights (wearable robotic exoskeleton; updated Nov 16, 2026):** $2.49B in 2025 → $3.52B in 2026 → $64.23B in 2034; CAGR 43.7% (2026-2034). Lower body 38% (2025); healthcare 39%; North America 38.7% ($0.96B). Sports is described only as "niche" — [Fortune Business Insights](https://www.fortunebusinessinsights.com/wearable-robotic-exoskeleton-market-104664)
- **ABI Research (research dated 3Q 2025, MD-XROBO-103):** $850M in 2025 → $2.2B in 2030, CAGR 21.4%. Industrial and commercial together are about 85%. Asia-Pacific is 46% of 2025 revenue, rising to 53% by 2030. 2025 country shares: US 20%, Japan 19%, Germany 14%, China 13%, South Korea 8%. Powered revenue is more than twice passive. On consumer: "a very small part of the market", "still in research and early prototype phases", commercial viability unproven — [ABI Research](https://www.abiresearch.com/news-resources/chart-data/exoskeleton-market-forecast-size-outlook)
- **ABI Research, older forecasts (older; superseded by the 3Q 2025 figures above):** an earlier ABI press release forecast the market would "top over US$5 billion in annual revenue over the next 10 years" — [ABI press release](https://www.abiresearch.com/press/fast-growing-exoskeleton-market-will-top-over-us5-billion-annual-revenue-over-next-10-years?hsLang=en). Trade press (publisher of the figure not verified; possibly ABI) cited "$5.8 billion in global revenue projected for 2028" — [I-Connect007](https://iconnect007.com/article/117105/exoskeleton-market-is-picking-up-58-billion-in-global-revenue-projected-for-2028/117108/milaero). ABI's own estimate has since been cut to about $2.2B for 2030, which shows how far forecasts have been revised downward.
- **Roots Analysis (press release):** $2.9B in 2025 → $20.3B by 2035 — [Roots Analysis press release](https://www.rootsanalysis.com/press-releases/exoskeleton-market.html)
- **Polaris Market Research:** $582.67M in 2025, CAGR 14.39% (2026-2034) — [Polaris](https://www.polarismarketresearch.com/industry-analysis/exoskeleton-market)
- **Coherent Market Insights:** $4.34B in 2025, CAGR 16.9% — [Coherent](https://www.coherentmarketinsights.com/market-insight/exoskeleton-market-1424)
- **Roots Analysis:** $2.9B in 2025, CAGR 20.8% (2026-2035) — [Roots Analysis](https://www.rootsanalysis.com/reports/exoskeleton-market.html)
- **Rehab-exoskeleton sub-market:** forecast "US$1,237 million by 2033" (press-release distribution, low quality) — [openPR](https://www.openpr.com/news/4672553/robotic-exoskeletons-for-rehabilitation-market-advances)

### Inferences
- For the paper, quote one conservative figure (Grand View: $0.59B in 2025, 14.5% CAGR) and one aggressive figure (Fortune: $2.49B, 43.7% for "wearable robotic"), and explain that scope definitions drive the spread. ABI's sub-$1B figure agrees with Grand View and MarketsandMarkets.
- Bottom-up check (inference): tens of thousands of Hypershell units at about $1,000-2,000 implies consumer revenue in the tens of millions of US$. That is small against $0.6-0.85B totals, which matches ABI's "minute part" characterisation but suggests consumer is no longer "prototype-only".

### Gaps
- IDTechEx exoskeleton forecast: not found in search. Its numbers are not included.
- No report gives a stand-alone consumer, sports or recreational exoskeleton market size. No figures exist for underwater or diving assistive devices.

---

## Q4. Which trends define 2024-2026?

### Takeaway
2024-2026 saw consumer hiking exos become real retail products, led by Chinese firms founded around 2021, with prices falling below $1,000. Knee-including consumer devices started appearing in 2025-26. AI-adaptive gait control became the main marketing claim. The medical segment consolidated around Medicare K1007 reimbursement. Industrial pure-plays and some early entrants were in financial distress.

### Cited Findings
- **Chinese consumer leaders.** Only Hypershell and Dnsys, "both Chinese companies founded in 2021", had consumer exoskeletons on sale at CES 2026, according to coverage. Hypershell claims "tens of thousands of units sold across 70+ countries" — [Tom's Guide CES 2026](https://www.tomsguide.com/wellness/fitness/i-powered-around-ces-2026-with-some-help-from-an-ultra-lightweight-exoskeleton); [Hypershell release](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html). By late 2026 Exoskeleton Index also lists Ascentiz, VIGX, NAVEE and WIM as available — [Exoskeleton Index](https://exoskeletonindex.com/best-consumer-exoskeletons/)
- **Price drops.** Hypershell's entry model fell from a $1,199 Pro X (2025 launch) to a $999 X Pro S (May 2026) — [T3](https://www.t3.com/active/outdoor-tech/hypershell-x-series-exoskeleton-review); [newswire.ca](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html). Dnsys X1 Lite is $689 — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)
- **Shift from hip-only to knee and full-leg.** Dnsys Z1 (2025), Hypershell Halo (IFA 2026, 4 motors), Mebotx Xtand, YRobot POWRKNEE and the Ascentiz modular knee module — [New Atlas](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/); [Hypershell](https://hypershell.tech/en-us/blogs/media-center/hypershell-halo-flagship-full-leg-exoskeleton-built-for-all-terrain-mobility); [Exoskeleton Report CES 2026](https://exoskeletonreport.com/2026/01/exoskeleton-related-news-jan-2-jan-10-week-2-2026-report-from-ces-2026/)
- **US knee-wear delays.** Skip MO/GO moved from a "late 2025" ship date to "Summer 2027" — [Skip](https://www.skipwithjoy.com/reserve/p/style-01-ej5na-hbs9d)
- **AI-adaptive control as the main claim.** Hypershell markets "HyperIntuition", TÜV Rheinland-verified end-to-end AI, with 0.31 s response — [newswire.ca](https://www.newswire.ca/news-releases/world-s-most-intuitive-exoskeleton-hypershell-introduces-the-new-hypershell-x-series-875955635.html). Dnsys advertises on-board AI recognising 7 activities — [New Atlas](https://newatlas.com/outdoor-gear/dnsys-z1-powered-knee-exoskeleton/)
- **Rental and tourism model in China.** Mount Tai rents at ¥60-80 per use, starting Jan 2025 — [Global Times](https://www.globaltimes.cn/page/202502/1327967.shtml); [CNN](https://www.cnn.com/travel/robotic-exoskeleton-hiking-china-intl-hnk/index.html)
- **Subscription software.** WIM premium software costs ₩9,900/month — [Exoskeleton Index prices](https://exoskeletonindex.com/exoskeleton-prices/)
- **Insurance and reimbursement.**
  - Medicare K1007 lump sum of $91,032 (2024) — [Exoskeleton Report](https://exoskeletonreport.com/2024/04/medicare-sets-reimbursement-rates-for-personal-exoskeletons-a-milestone-for-accessibility/)
  - 2025 ALJ ruling for ReWalk — [MassDevice](https://www.massdevice.com/judge-backs-medicare-lifeward-personal-exoskeleton/)
  - Commercial payers split (Medica: not covered) — [Medica](https://partner.medica.com/-/media/documents/provider/coverage-policies/powered-exoskeleton-cp.pdf?la=en&hash=2A008F1B8944017AF49AEEC2E6B5ED95)
  - Reports that UnitedHealthcare and Humana approved prior authorisations in Nov/Dec 2025 come from a secondary blog — [Mobilitatlas](https://www.mobilitatlas.com/blog/exoskeleton-guide.html) (unverified)
  - First self-balancing home exo cleared: Wandercraft Eve, Aug 2026 — [New Atlas](https://newatlas.com/robotics/wandercraft-eve-exoskeleton-self-balancing/)
- **Consolidation and distribution deals.**
  - Wandercraft acquired Ekso Bionics (Oct 2026) — [HIT Consultant](https://hitconsultant.net/2026/10/02/wandercraft-acquires-ekso-bionics-robotic-mobility-physical-ai-exoskeleton-continuum/)
  - Ottobock will distribute WIRobotics WIM S in the US and Canada (Nov 2026) — [trading-treff.de](https://trading-treff.de/aktien/ottobock-aktie-vertriebsvereinbarung-mit-wirobotics-unterzeichnet)
  - Earlier Ekso merger and separation process — [Mobility Management, Jan 2026](https://mobilitymgmt.com/ekso-bionics-pursues-merger-possible-separation-of-exoskeleton-business/)
- **Distress and exits.**
  - German Bionic insolvency (Nov 2025) — [deutsche-startups.de](https://www.deutsche-startups.de/2025/11/18/startupticker-german-bionic-libra-xange-stoertebekker/)
  - ATOUN dissolved (2022, older) — [Exoskeleton Report](https://exoskeletonreport.com/2022/04/notice-of-dissolution-of-atoun-inc/)
  - Samsung Bot Fit B2C launch repeatedly delayed — [dealsite.co.kr](https://dealsite.co.kr/articles/156845)
- **Military / occupational.** USAF trials of the Roam Forge — [Exoskeleton Report](https://exoskeletonreport.com/2026/01/exoskeleton-and-wearable-robotics-related-news-jan-18-25-week-4-2026/). Battery-powered back exos (Ottobock IX BACK VOLTON, 2025) — [Ottobock](https://corporate.ottobock.com/en/media/media-information/exoskeletons)
- **Grand View notes:** Asia Pacific is the fastest-growing region (18.6% CAGR), and non-powered is the fastest-growing technology (17.4% CAGR) — [Grand View Research](https://www.grandviewresearch.com/industry-analysis/exoskeleton-market-report)

### Inferences
- The underwater device sits in a niche with no commercial competitors. The closest market analogues are consumer knee and full-leg recreation devices (Dnsys Z1, Hypershell Halo, Skip MO/GO). Among them, specs such as mass and runtime, plus the AI and adaptive-control trend, are the most relevant benchmarks. Medical K1007 devices are the closest analogue for regulatory pathway and price ceiling.
- Skip's ship date slipping to 2027 and Samsung's delayed launch suggest that knee-level consumer actuation (fit, cuff comfort, descent control) is harder to bring to market than hip assist. This is consistent with CES reviewers' comments on MO/GO cuff comfort, but that is an inference from limited evidence.

### Gaps
- I found no hard data on insurance coverage for consumer or knee OA devices (for example Roam Ascend Medicare coverage status in 2025-2026).
- I found no unit-shipment statistics by segment; ABI's tables are paywalled.
- CE or MDR status of consumer exos in Europe was not established.
