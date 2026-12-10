# Source validation: underwater knee exoskeleton landscape report

Validated 4 December 2026 against `research/reports/Underwater knee exoskeleton landscape.md` and its notes. Chip datasheet values are out of scope (a separate agent checks them). Everything was read online; no file was added to the project. "Our arithmetic" marks numbers I computed.

## Summary

**Counts (86 claims checked; Sarcos is not cited in the report, so it is listed but not counted):**

| Status | Count |
|---|---|
| VERIFIED | 56 |
| PARTIAL | 20 |
| UNVERIFIABLE | 7 |
| CONTRADICTED | 3 |

**Claims the paper must not use as written:**

1. The 2026 sit-to-stand meta-analysis giving "−1.7% (powered) and −3.2% (unpowered)" metabolic change, "with device mass offsetting the assistance" (row 37). The abstract describes an EMG meta-analysis and finds no significant link between device weight and effect.
2. "One press summary says oxygen uptake fell by 22.7% (EurekAlert 1106353)" (row 85). That release says air consumption.
3. Cyberdyne HAL Single Joint as a Japanese "rental" product (row 51). Cyberdyne says it does not rent it to individuals.
4. The diver-drag law D = 115.7·V^1.57 and Wojtków's knee angular velocities (rows 22, 27). The primary text could not be reached and the law is not in the Pendergast 2003 abstract.
5. SWUM "Ca 0.65, Cn 1.08 with about 5% error" (row 25). The abstract gives about 10% error, and the coefficients were not seen.
6. The 2022 J Bionic Eng "−6.85% metabolic" figure (row 36). It is not in the abstract, and the paper is a narrative review, not a meta-analysis.
7. The DPV market of "$1.01B, 12.65% a year" (row 60). It comes from one paywalled source that shows no figures.
8. Wu's "−22.8 ± 5.3% vs assist off" (row 3). It is unverifiable, and its SD matches the gastrocnemius figure (−20.6 ± 5.3%), which suggests a transcription slip. Check it against the full text.
9. The DiveMate "24–30% faster kicking at peak" (row 12). It was not found in the arXiv text.
10. The MuJoCo documentation quoted in quotation marks (row 80). The wording differs from the docs.
11. Coherent's "$4.34B in 2025" as the top of the market range (row 57). The live page no longer shows it.

**Five most important corrections:**

1. **The sit-to-stand meta-analysis is misreported.** Li et al. 2026 (J Bionic Eng, doi 10.1007/s42235-026-01022-5) pools 54 designs and 35 EMG effect sizes. It finds a 20.79% overall EMG reduction (37.27% for powered rigid devices) and "no statistically significant association" between weight and efficacy. Drop the metabolic numbers and the mass-penalty sentence, or recheck them against the full text.
2. **PEAKED's n = 9 is in the primary source.** The T-RO abstract (doi 10.1109/TRO.2025.3543264) itself reports nine participants and −29.77 ± 7.68 / −25.70 ± 5.99 / −18.35 ± 4.53% air consumption rate. The second task is a *breaststroke* kick, which the press calls a frog kick. Cite T-RO, not ScienceNet, and drop "pending the full text". DiveMate's authors report that study's net gas saving as 29.7%.
3. **The press conflict citations are wrong.** EurekAlert 1106353 says air consumption, not oxygen uptake. Its "world's first" claim is limited to a portable system that assists divers' *knee* movement. That claim is narrower than the one conflict 8 rebuts, and it is consistent with the claim the report recommends.
4. **Several market facts have moved.**
   - Skip MO/GO now ships in Spring 2027, not Summer 2027.
   - Coherent now gives $5.08B for 2026 and a 17.1% CAGR (2026–2033); no 2025 figure of $4.34B appears.
   - The MarketsandMarkets conflict resolves to 29.4%. Our arithmetic: (2.03/0.56)^(1/5) − 1 = 29.4%, so the 19.2% on the same page is an error.
   - Hypershell Halo's 2.6 kg and 3.2 kg are both without the battery: 2.6 kg is the frame alone and 3.2 kg includes the harness.
5. **The open-source licences need qualifiers.** ODrive's MIT licence covers only the legacy v3.x firmware. Firmware for the current ODrive Pro, S1 and Micro is closed and available only under NDA. VESC firmware is GPL-3.0-or-later, from its source headers; the GitHub API reported no licence because there is no top-level LICENSE file. Also, the Boon gastrocnemius "+11% at peak" was not significant (p = 0.26), so the "land knee devices raise calf activity" contrast is weak.

## Validation table

Status key: VERIFIED = I saw it in the source; PARTIAL = the number or wording differs (correct value given); UNVERIFIABLE = paywalled or unreachable; CONTRADICTED = the source says otherwise.

### A. Underwater and swimming devices (report Table 1 and text)

| # | Claim (exact numbers) | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 1 | Wu 2025, T-RO 41:6364–6383, doi 10.1109/TRO.2025.3621405, first author Xianda Wu | Crossref | VERIFIED | Crossref: 8 authors, first Xianda Wu, 41:6364–6383. The title ends "…Through Knee Assistance". DOI registered 14 Oct 2025. | https://api.crossref.org/works/10.1109/TRO.2025.3621405 ; IEEE Xplore doc 11202658 |
| 2 | Wu: n = 6 experienced divers; net air −22.7 ± 10.0%; peak quadriceps −20.9 ± 7.5%; average gastrocnemius −20.6 ± 5.3%; vs no exo | Crossref / T-RO | VERIFIED | All in the T-RO abstract; the comparator is normal diving without the exoskeleton. | doi 10.1109/TRO.2025.3621405 (abstract via Semantic Scholar API) |
| 3 | Wu: −22.8 ± 5.3% vs assist off; EMG n = 5; ≈9 kg; 6:1 gear; 312 W motor; 0.457 m/s; 50 m pool at 2 m; 124.8 Wh | T-RO full text (via notes) | UNVERIFIABLE | Paywalled; the Xplore page rendered empty. The 5.3% SD equals the gastrocnemius SD, so check for a transcription slip. | IEEE Xplore doc 11202658 (full text) |
| 4 | PEAKED (SIAT) in T-RO 41:2127–2143; n = 9; air consumption rate −29.77 ± 7.68% flutter kick, −25.70% frog kick, −18.35% underwater walking | T-RO; ScienceNet for n | VERIFIED | The T-RO abstract states nine participants and all three values (±5.99, ±4.53). The second task is a "breaststroke kick" in T-RO. First author Xiangyang Wang. | doi 10.1109/TRO.2025.3543264 |
| 5 | The Science Robotics item is a Focus (perspective) of Oct 2026; PEAKED preceded Wu in the same volume | T-RO; Sci. Robot. | VERIFIED | Crossref: Sci. Robot. 11(119) eaed7305, 21 Oct 2026, 11 SIAT authors, one-line abstract. EurekAlert calls it a Focus article. T-RO DOIs registered 18 Feb 2025 (PEAKED) and 14 Oct 2025 (Wu). | doi 10.1126/scirobotics.aed7305 ; https://www.eurekalert.org/news-releases/1150427 |
| 6 | PEAKED is a hip flexion/extension suit with a two-way "lasso" cable and cascaded force-integral control | ScienceNet | PARTIAL | The T-RO abstract describes a soft lower-limb exosuit that assists bidirectional leg movement with a cascade force-integral controller. Neither "PEAKED" nor "hip" appears in the T-RO title or abstract; both come from press. | doi 10.1109/TRO.2025.3543264 |
| 7 | PEAKED ≈10 N·m assist; handrail-based setup (DiveMate authors' estimate) | DiveMate arXiv | VERIFIED | DiveMate estimates about 10 N·m peak and calls the setup a "static handrail paradigm". It also lists that study's net gas reduction as 29.7%. | https://arxiv.org/html/2606.11704 |
| 8 | DiveMate: 4.86 kg; peaks at 30 N·m, assists at 22 N·m; 24 V 3000 mAh, ≈1 h; Xsens MTi-3; kick detection 99.6%, 53 ms | arXiv 2606.11704 | VERIFIED | 30 N·m peak and 22 N·m rated continuous; LiPo battery; 99.6 ± 0.2%, 53.2 ± 2.1 ms. | https://arxiv.org/html/2606.11704 |
| 9 | DiveMate: n = 7 first-time male users (86 kg); pool; net gas −47.0%, gross −35.5%, CoT −31.4%, dive duration +54.9%; 2 divers at 30 m in Fuxian Lake | arXiv; SmartBot | VERIFIED | 86.0 ± 10.9 kg. Indoor pool 25 × 13.3 × 1.6 m. Open water was a feasibility trial: 2 divers, target depth 30 m, 100 m swim along the lake floor. The SmartBot abstract also gives +42.9% travel distance per unit of gas. | doi 10.1002/smb2.70066 ; arXiv 2606.11704 |
| 10 | DiveMate comparator: device worn, harness unfastened, assist off | arXiv | VERIFIED | The authors note it is not a coupling-matched zero-torque control. | arXiv 2606.11704 |
| 11 | DiveMate: rectus femoris RMS −28.2% (p = 0.0504); thigh range +23.4% (p = 0.078) | arXiv | VERIFIED | Peak RF also −28.2% (p < 0.05). | arXiv 2606.11704 |
| 12 | DiveMate: divers "kicked 24–30% faster at peak (p < 0.05)"; 22 N·m was "the level every participant chose" | arXiv | UNVERIFIABLE | No kick-speed comparison was found in the first 100k characters of the HTML. On torque, the paper says all participants used 22 N·m in formal trials; that they *chose* it was not confirmed. | arXiv 2606.11704 (check the remaining text and figures) |
| 13 | DiveMate is peer-reviewed in SmartBot 2026 | SmartBot DOI | VERIFIED | "Improving Human Diving Endurance With a Field-Deployable Exoskeleton", Zhou Z. … Wang Q., SmartBot e70066, 20 Oct 2026. arXiv v2 dated 10 Oct 2026. | doi 10.1002/smb2.70066 |
| 14 | Vanderbilt: hip testbed, frameless BLDC with 90:1 chain, ≈150 N·m continuous, 50 N thrust at 0.5–1.1 Hz, viscous hip load, thrust ∝ (amplitude × frequency)², constant thrust per watt; human finned range 0.5–1.5 Hz | ICRA 2023; Robotica 2024 | VERIFIED | Allied Motion MF0095020 motor, three-stage 90:1 chain. 150 N·m is a design target, not a measured capability. ≈50 N at 0.5/0.7/1.1 Hz. Robotica 42(9):3005–3018 is open access (CC BY). ICRA 2023 pp. 10471–10477. | doi 10.1017/S0263574724001231 ; doi 10.1109/ICRA48891.2023.10161195 |
| 15 | PKU 2018 = a "soft concept" | CBS 2018 | PARTIAL | The CBS 2018 paper (Zhang Z. et al., pp. 139–143) already built the first "Powered Swimsuit" prototype, with a back cabin and cables to the fins, and tested one subject doing frog kicks. | doi 10.1109/CBS.2018.8612270 |
| 16 | PKU 2020 Powered Swimsuit: 3 competitive swimmers; breaststroke with fins; peak sEMG −49.1% gastrocnemius, −74.5% soleus; comparator "not stated" | T-MRB 2020 | PARTIAL | Numbers verified (49.13%, 74.51%; T-MRB 2(3):447–462). The comparator *is* stated: breaststroke without assistance. | doi 10.1109/TMRB.2020.2993360 |
| 17 | RADMCS: two T200 thrusters clamped to the tank; 8 divers; felt at ≈10% of max; shifted and pinched at ≈80% in the ocean; not an exoskeleton | arXiv 2610.01906 | VERIFIED | Kutzke & Sattar, 1 Oct 2026. The unit is *strapped* to the tank with standard tank straps. The pinch was at the diver's head, at 80% thrust, in one open-water fit test (P8). | https://arxiv.org/html/2610.01906 |
| 18 | Hunan cable hip exo: 3 elite swimmers; heart-rate outcome only | J Field Robot 2024 | VERIFIED | Chen & Hu; IMUs plus a sports watch. Published online 2 Dec 2024, issue 42(5):1874–1886. | doi 10.1002/rob.22484 |
| 19 | SIAT amphibious hip exo: 7 subjects, land treadmill, AO + TCN-LSTM; underwater training data from a swimming simulator | Front Neurosci 2024 | PARTIAL | 7 subjects, treadmill, AO + TCN-LSTM and sEMG fatigue are verified. The swimming-simulator training data is not in the abstract (full text not read). | doi 10.3389/fnins.2024.1472184 |
| 20 | IHMC ICRA 2004; PKU AIM 2025 knee design; ICARM 2025 phase estimator; SIAT T-MECH 2026 | DOIs | VERIFIED | Neuhaus et al. 2004 pp. 4893–4898; Ju et al. AIM 2025; Zhang C. et al. ICARM 2025 pp. 1014–1019; Wang X. et al. T-MECH 31(5):5089–5099 (Oct 2026). | Crossref for each DOI |

### B. Fin-swimming energetics benchmarks (report Table 2)

| # | Claim (exact numbers) | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 21 | Scuba at 0.6 m/s costs 0.88 kJ/m; overall efficiency 0.10 | Pendergast 2003 | VERIFIED | Eur J Appl Physiol 90:377–386. | PubMed 12955519; doi 10.1007/s00421-003-0919-y |
| 22 | Diver drag D = 115.7·V^1.57 (Pendergast, quoted by Wojtków) | Wojtków 2017 | UNVERIFIABLE | Not in the Pendergast 2003 abstract. The Wojtków DOI is registered with DataCite (no Crossref record) and resolves to actabio.pwr.wroc.pl, whose TLS certificate fails. Trace the law to its original Pendergast paper before using it. | Original Pendergast source (unidentified) |
| 23 | Average-fin VO₂ = 0.25 + 1.03·V + 1.83·V² L/min (male divers) | Pendergast UHM 2003 | VERIFIED | 10 male divers, 8 fins, 60 m annular pool; r² 0.997. | PubMed 12841609 |
| 24 | Distance per kick ≈0.9 m (bi-fins), 1.22 m (monofin); Froude efficiency 0.66–0.76 | Zamparo 2006 | VERIFIED | 0.90 m is for the small-flexible and large-stiff fins; ηF is 0.66, 0.67 and 0.76. Caveat: 10 college swimmers swimming at the *surface*, not scuba divers. | PubMed 16341874; doi 10.1007/s00421-005-0075-7 |
| 25 | SWUM: Ca = 0.65, Cn = 1.08, about 5% model error | Nakashima 2007 | PARTIAL | The abstract confirms coefficients identified from a rotating limb but gives about **10%** error. The values 0.65, 1.08 and Ct 0.036 were not seen, because the J-STAGE PDF reset the connection twice. | doi 10.1299/jfst.2.56 (J-STAGE PDF) |
| 26 | SWUM monofin speed within 10% of measured | Nakashima 2010 | VERIFIED | The cycle-averaged speed agreed within 10%. | doi 10.1299/jbse.5.408 |
| 27 | Peak knee angular velocity 123 °/s at 0.38 m/s, 157 °/s at 0.49 m/s | Wojtków 2017 | UNVERIFIABLE | Full text unreachable (see row 22). Bibliographic details: Acta Bioeng Biomech 19(4):117–125. | doi 10.5277/ABB-00998-2017-01 |
| 28 | Bare-leg drag coefficient falls 0.3 → 0.1 through knee extension | Pöyhönen 2000 | VERIFIED | Measured on a lower-leg *prosthesis model* on a dynamometer at 250–300 °/s; with a hydro-boot it falls from 1.0 to 0.8. | PubMed 10675666 |
| 29 | Inexperienced divers shift from a hip/thigh to a knee/calf style; 31.5 vs 23.7 L/min at the same load | Koch 2022 | VERIFIED | 31.5 ± 7.1 vs 23.7 ± 5.9 L/min at the 5 kg step, for beginners (<100 dives) vs advanced divers. Suspended-weight ergometry in a hyperbaric chamber at 20 m. | doi 10.1007/s00421-022-05009-y |
| 30 | Monofin tips meet the flow at ≤37° | Rejman 2009 | VERIFIED | 37° on the downstroke, 26° on the upstroke. | PubMed 20095455 |

### C. Land exoskeleton evidence

| # | Claim (exact numbers) | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 31 | Joshi: knee, n = 7 squats, 15.7 N·m vs 81.9 N·m, moment −21.5%, VM EMG −26.7%, AK80-9, TCN, τ = k·τ̂(t−Δt), SCONE + Hyfydy | arXiv 2610.41981 | VERIFIED | 15.7 ± 1.7 N·m; 81.9 → 64.3 N·m (p = 0.006); AK80-9 V3.0; commands clamped to 18 N·m. 0.21 N·m/kg is derived (15.7/76.5 kg). Preprint of 30 Oct 2026, not peer-reviewed. | https://arxiv.org/html/2610.41981 |
| 32 | Luo 2024: ≈8 h on one RTX 3090; 208 muscles; thigh IMUs only; −24.3% walk, −13.1% run, −15.4% stairs; only pseudocode released | Nature / PMC | VERIFIED | Methods: 8 h on an RTX 3090; 50-DoF model with 208 skeletal muscles; one IMU per thigh; n = 8; the code statement offers pseudocode. Nature 630:353–359. | doi 10.1038/s41586-024-07382-4 ; author manuscript https://escholarship.org/uc/item/6b18n7f7 |
| 33 | Molinaro 2024: 28 activities, R² 0.83; effort −5.3 to −19.7% vs zero torque | Nature (RePEc) | VERIFIED | Reductions were tested on 10 activities, measured as metabolic cost or biological joint work depending on the task. Co-authors are affiliated with X and Skip. Nature 635:337–344. | PubMed 39537888 |
| 34 | Boon RA-L 2025: 2.6 kg per leg; 0.38–0.71 N·m/kg; RF −41%, VM −26%, VL −29%; gastrocnemius +11% at peak; no torque–EMG correlation | RA-L / CDC stacks | PARTIAL | All numbers verified, but the gastrocnemius +11% was **not significant** (p = 0.26) and the mean rose only 3%. The abstract headline is −32% average peak quadriceps EMG. 2.6 kg is per device, including the battery. | doi 10.1109/LRA.2025.3551543 |
| 35 | Su lab squat: metabolic −12.8%, extensor EMG −39 to −43% | NSF PAR | VERIFIED | Yu et al. 2025, Ann Biomed Eng; n = 7; −39.4 to −43.2%. | doi 10.1007/s10439-025-03696-0 |
| 36 | A 2022 review gives −6.85% average metabolic change | J Bionic Eng 2022 | UNVERIFIABLE | Not in the abstract (Qiu et al., 20(2):436–469). The paper is a narrative systematic review, and the full text is behind a login. | doi 10.1007/s42235-022-00289-8 |
| 37 | 2026 sit-to-stand meta-analysis: metabolic −1.7% powered, −3.2% unpowered; device mass offsets assistance | J Bionic Eng 2026 | CONTRADICTED | Li et al. 2026 is an EMG meta-analysis of 54 designs: −20.79% EMG overall, −37.27% for powered rigid devices, and no significant association between device weight and efficacy. The metabolic figures are not in the abstract (they came from a search snippet). | doi 10.1007/s42235-026-01022-5 |
| 38 | Hypershell X Ultra S: company-commissioned SGS test, O₂ up to −39.2% | PR Newswire | PARTIAL | The release says "SGS-certified testing": O₂ up to −39.2% and heart rate up to −42.7%. Who commissioned it, the protocol and the model are not stated. Treat it as a manufacturer claim. | PR Newswire release, 20 May 2026 |

### D. Market (all exosuit types) and diving

| # | Claim (exact numbers) | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 39 | Dnsys Z1: 680 g per unit; from $1,049; Kickstarter July 2025 | New Atlas; Dnsys | PARTIAL | New Atlas (23 Jul 2025): 680 g per unit, dual $899 pledge / $1,499 retail, 450 W per unit. The $1,049 sale price was not seen: dnsys.ai returned HTTP 429 twice. "−35% tibial force" is a manufacturer claim and is not in New Atlas. | New Atlas 2025-07-23 |
| 40 | Hypershell Halo: hip + knee, 4 motors, $2,299, 1,490 W | Hypershell blog | VERIFIED | Blog of 3 Sep 2026 (IFA Berlin): 4 motors, 1,490 W, 370 g battery, 20 km. The $2,299 price is on Exoskeleton Index (updated 19 Nov 2026), not on the blog. | Hypershell blog; https://exoskeletonindex.com/exoskeleton-prices/ |
| 41 | Halo 3.2 kg without battery (2.6 kg elsewhere); ships from late Nov 2026 | Hypershell | PARTIAL | Hypershell's store pages give 2.6 kg for the frame alone and 3.2 kg with the wearable harness, both **excluding** the battery. The ship date is not on the cited blog; Tom's Guide says it launches in November. | Hypershell CA/UK product pages |
| 42 | Hypershell X Ultra S / Max S / Pro S: $1,999 / $1,499 / $999; 22 / 22 / 18 N·m; 1,000 / 1,000 / 800 W; May 2026 | PR Newswire | VERIFIED | 20 May 2026. | PR Newswire release |
| 43 | Skip × Arc'teryx MO/GO: $4,999; ships Summer 2027 | Skip reserve page | PARTIAL | $4,999 with a $99 deposit is verified. The page, checked 4 Dec 2026, now says "Ships to you in Spring 2027". It also lists about 2.5 h uphill runtime at assist level 3. | https://www.skipwithjoy.com/reserve/p/style-01-ej5na-hbs9d |
| 44 | Wandercraft bought Ekso Bionics, Oct 2026 | HIT Consultant | VERIFIED | Ekso Bionics, Inc. was bought from a subsidiary of ChronoScale Holdings. Terms undisclosed; signed and closed at once; announced 1–2 Oct 2026; more than 700 centres. | HIT Consultant 2026-10-02 (the company release was not found) |
| 45 | Wandercraft Eve FDA-cleared Aug 2026 | New Atlas | VERIFIED | FDA 510(k) K260381, decision 3 Aug 2026; US launch 17 Sep 2026 (press). | FDA 510(k) database K260381 |
| 46 | German Bionic filed for insolvency, Nov 2025 | deutsche-startups (403) | VERIFIED | Company release of 17 Nov 2025: regular insolvency at the Augsburg local court; about 70 staff; preliminary administrator appointed. | https://www.germanbionic.com/news/filed-regular-insolvency-proceedings-open-the-door-for-strategic-realignment |
| 47 | Sarcos | not cited | NOT CITED (not counted) | If used: Sarcos renamed itself Palladyne AI in 2024 and dropped its exoskeleton hardware (Guardian XO). Secondary sources only. | Company filings (not checked) |
| 48 | Dephy Sidekick (ex-ExoBoot): $4,500; CES Jan 2026 | Exoskeleton Index | VERIFIED | Launch release 6 Jan 2026; $4,500 starter pack. 1.4 kg per side not checked. | Exoskeleton Index prices; Dephy release 2026-01-06 |
| 49 | Lifeward ReWalk 7 FDA-cleared March 2025 | MassDevice / notes | VERIFIED | 510(k) announced 13 Mar 2025. | Lifeward IR release 2025-03-13 |
| 50 | Cyberdyne HAL Single Joint: knee or elbow, ≈1.5 kg, bioelectric control | Exoskeleton Report | VERIFIED | ≈1.5 kg excluding the controller and battery; ankle and shoulder kits optional; CE-marked; FDA Class I registered. | https://cyberdyne.jp/en/products/hal-singlejoint-medical |
| 51 | HAL Single Joint price/status = "Rental (Japan)" | Exoskeleton Report / notes | CONTRADICTED | Cyberdyne's page says it does not rent the product to individual users and gives no price. | Cyberdyne product page |
| 52 | Ottobock acquired suitX (Nov 2021) | Business Wire (403) | VERIFIED | Announced 3 Nov 2021: 100% acquisition, terms undisclosed. | Ottobock newsroom, 2021-11-03 |
| 53 | Keeogo: FDA K201539 (2020) | innolitics mirror | VERIFIED | B-Temia Keeogo Dermoskeleton System; substantially equivalent 9 Sep 2020; product code PHL. 40 N·m not checked. | FDA 510(k) database K201539 |
| 54 | Grand View: $590M (2025), 14.5% CAGR | Grand View | VERIFIED | $694.5M (2026), $1.79B (2033), CAGR 2026–2033. Lower body 40.7%, healthcare 48.8%. Published Sep 2026. | Grand View report page |
| 55 | ABI: $850M; consumer "a very small part" | ABI | VERIFIED | $2.2B by 2030, 21.4% CAGR (3Q 2025). The page's own "254% growth" does not match: our arithmetic gives ≈159%. | ABI chart page |
| 56 | MarketsandMarkets $0.56B (2025); 29.4% vs 19.2% CAGR on one page | M&M | VERIFIED | Both CAGRs appear on the page (published May 2025). 29.4% matches the endpoints $0.56B → $2.03B (our arithmetic), so 19.2% is the error. | M&M report page |
| 57 | Coherent: $4.34B (2025), 16.9% CAGR (top of the $0.56–4.34B range) | Coherent | PARTIAL | The live page gives no 2025 value: $5.08B (2026) → $15.34B (2033), 17.1% CAGR. Restate the range as "$0.56B (M&M 2025) to $5.08B (Coherent 2026)", or quote by scope. | Coherent report page |
| 58 | Fortune: $2.49B (2025), 43.7% CAGR | Fortune | VERIFIED | $3.52B (2026) → $64.23B (2034), CAGR 2026–2034; updated 16 Nov 2026. "Wearable robotic" scope. | Fortune report page |
| 59 | Core scuba equipment $0.81–1.43B (2025) | Barchart/Mordor; MarketResearch.com | PARTIAL | Mordor's figure of $0.81B (2025) → $1.17B (2030, 7.65%) was seen in search extracts; the Barchart page rendered blank. Mordor is inconsistent with itself: one listing ends in 2031 at 6.32%, and another report gives $2.23B. The $1.43B figure was not checked. | Mordor Intelligence report page |
| 60 | Diver propulsion vehicles $1.01B, 12.65% a year | 360iResearch | UNVERIFIABLE | Paywalled: the page shows no figures. Single source. | — |
| 61 | 2.7M US divers in 2022; casual +12.1%, core −5.1% | Divernet | VERIFIED | Divernet 28 Feb 2023, citing the SFIA 2023 Topline report via BODI. | Divernet (primary SFIA report paywalled) |
| 62 | Seakool D2: thigh thrusters, 13 kg each, 7.2 km/h, 33 min–2 h, 6 kg, 20 m, $998 / $1,689 | New Atlas | VERIFIED | Indiegogo, Jun 2023. | New Atlas 2023-06-26 |
| 63 | Jetdive Pro: hip thrusters ≈8 kgf each (unit error), 2.5 m/s, 99.36 Wh, ≈1 h, 6.5 kg, 30 m, $759 / $1,199 | New Atlas | VERIFIED | The article gives "17.6 lb ft" per unit, a torque unit, which confirms the unit error. Kickstarter, May 2024. | New Atlas 2024-05-01 |
| 64 | CudaJet: £22,500; 40 kg thrust; ≈3 m/s; 90 min; 13.5 kg; 3 m factory depth, settable to 40 m | New Atlas | PARTIAL | Price, thrust, speed and runtime verified. Mass ≈14 kg including the harness. New Atlas gives 40 m maximum depth and does not mention a 3 m factory setting. Began as a Loughborough student project. | New Atlas 2025-05-19 |
| 65 | Sublue MixPro / Navbow+ / Vapor Pro: 110 / 137 / 249 N; $599–4,848 | Sublue | PARTIAL | Thrust, speed, Wh and mass verified, and Navbow+ is 137 N (which settles conflict 12). Prices are now $549–4,099 on sale and $699–4,848 regular. | https://store.sublue.com/pages/compare-learn |
| 66 | SAC ≈20 L/min for light-to-moderate work at the surface | DAN | VERIFIED | DAN gives 8 / 20 / 70 L/min for rest / light-moderate / vigorous work at the surface. | https://dan.org/?p=249 |
| 67 | US Navy: 20 L/min swimming at 0.5 kn | tpub mirror | VERIFIED | The text is in the tpub mirror (Fig. 3-6 context). | Official US Navy Diving Manual (NAVSEA SS521-AG-PRO-010), not the mirror |
| 68 | FAA: ≤100 Wh flies freely; 101–160 Wh needs airline approval, at most 2 spares | FAA PackSafe | VERIFIED | Seen in faa.gov text through search extracts; the page blocked my direct fetch. Spares must be in carry-on, and >160 Wh is forbidden. | https://www.faa.gov/hazmat/packsafe/lithium-batteries |

### E. Patents (Google Patents; status per Google, not legal advice)

| # | Claim | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 69 | CN117382853B: SIAT; granted 17 Feb 2026; PCT family; waterproof waist motors and spools, front and rear ropes through tension sensors to a knee pad, assisted/free switching | Google Patents | VERIFIED | Filed 30 Oct 2023; estimated expiry 30 Oct 2043; WO2025091628A1. Claim 1 covers the waist, mirrored power systems, knee pad, front and rear steel ropes, and a spool whose wire ends switch between fixed and free. The waterproof motor and tension sensors are in **dependent** claims 4 and 6. | https://patents.google.com/patent/CN117382853B/en |
| 70 | CN115674162B: PKU; one-way clutch + pre-tensioned scroll-spring wire drive; granted 31 May 2024; expires 2042; likely WO2024092608A1 | Google Patents (A page) | VERIFIED | Granted 31 May 2024; estimated expiry 3 Nov 2042. Claim 1: bumps in an arc groove form the one-way clutch, plus a pre-loaded scroll spring and a torque sensor. The WO document appears only as a "similar document", so family membership is unconfirmed. Link the B page. | https://patents.google.com/patent/CN115674162B/en |
| 71 | CN110742777A: PKU chain-link continuum bent by a Bowden wire; rejected 2021 | Google Patents | VERIFIED | Filed 14 Oct 2019; published 4 Feb 2020; rejected after publication on 24 Dec 2021 (Google's "Pending" label is stale). CN110742776B was not checked. | https://patents.google.com/patent/CN110742777A/en |
| 72 | CN114848252B: PKU waist belt whose wire loops suspend the thigh straps; active to 2042 | Google Patents | VERIFIED | Granted 7 Jul 2023; estimated expiry 29 Apr 2042. Claim 1: a closed steel-wire loop in an annular sheath links each thigh strap to the waistband. | https://patents.google.com/patent/CN114848252B/en |
| 73 | US12090069B2: Dephy; granted 17 Sep 2024; water-resistant boot with sealed housing, shaft seal and internal encoder | Google Patents | VERIFIED | "Systems and methods for a water resistant active exoskeleton"; filed 25 Aug 2020; estimated expiry 29 May 2043; WO2022046703A1. The summary is from the abstract and description; the claim text was not read. | https://patents.google.com/patent/US12090069B2/en |

### F. Open source and tools

| # | Claim | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 74 | OpenExo: CERN-OHL-P v2 hardware, LGPL v3 software; $1–2k per joint; knee "coming soon"; not for personal/medical/commercial use; 402 stars | GitHub; NAU site | VERIFIED | All seen. The LICENSE.md links the GPL-3.0 page for its LGPL, a small inconsistency in the file. | https://github.com/naubiomech/OpenExo/blob/main/LICENSE.md |
| 75 | ODrive is an MIT-licensed open controller | GitHub API | PARTIAL | MIT covers only the legacy v3.x firmware, which is no longer developed. Firmware for ODrive Pro, S1 and Micro is not public (NDA only). | ODrive README |
| 76 | VESC licence "unreported" | GitHub API | PARTIAL | The source headers state GPL v3 or later. The repo has no top-level LICENSE file, which is why the API reported none. | vedderb/bldc main.c header |
| 77 | SimpleFOC MIT; moteus Apache-2.0; MyoSuite and opensim-core Apache-2.0 | GitHub | VERIFIED | GitHub API, 4 Dec 2026. | GitHub API |
| 78 | MuJoCo 4.1.0 released 1 Dec 2026: pull-only cables, multi-turn spools, ellipsoid drag-derivative fix; 4.0 `sidesite` change | changelog | VERIFIED | The pull-only change is marked breaking (springlength semantics). Spools use the new `turns` attribute. 4.0.0 is dated 6 Nov 2026. | MuJoCo changelog |
| 79 | 4.1.0 is "four minor versions past our 3.14" | changelog | PARTIAL | After 3.14 came 3.15–3.17, then a major-version bump to 4.0.0 with breaking changes, then 4.1.0. Call it a major-version upgrade. | MuJoCo changelog |
| 80 | MuJoCo docs: "proper fluid dynamics simulation is out of scope"; drag coefficients "require tuning to the problem"; ellipsoid added mass cannot be scaled | fluid docs | PARTIAL | The added-mass point is verified. The other two quotes are paraphrases. The docs say "Proper simulation of fluid dynamics is beyond the scope of MuJoCo", and say the drag terms need tuning to problem-specific physics and scales. Fix the quotation marks. | MuJoCo fluid docs |
| 81 | MyoAssist 1.0 (Aug 2026): 15 device models; PPO, CMA-ES and reflex; no knee exo, no fluid, no quantitative validation | bioRxiv | PARTIAL | 15 device models, an RL framework plus a controller-optimisation framework, and a 416-muscle model: verified from the abstract (posted 26 Aug 2026). The negative claims were not seen: the full text returned HTTP 503. | doi 10.64898/2026.08.25.746839 |
| 82 | AddBiomechanics: 273 subjects, >70 h | arXiv 2406.18537 | VERIFIED | More than 24M frames. | arXiv 2406.18537 |
| 83 | Cybathlon 2024: KAIST WalkON Suit F1 won; Cybathlon on "strategic pause" | Exoskeleton Report; cybathlon.com | VERIFIED | 1st KAIST (6 min 41 s), 2nd VariLeg enhanced (OST), 3rd ChiangMaiU EXO 2. The pause is stated on cybathlon.com, with no next date. The official results page was not reached. | Exoskeleton Report 2024-10; cybathlon.com |
| 84 | Isaac Sim needs an RTX 4080 16 GB and 32 GB RAM | NVIDIA docs | VERIFIED | Minimum tier, docs updated 14 Oct 2026. GPUs under 16 GB "may be insufficient" for complex scenes. | NVIDIA Isaac Sim requirements |

### G. Claims inside report Table 12 not covered above

| # | Claim | Cited source | Status | Correct value / note | Best source |
|---|---|---|---|---|---|
| 85 | "One press summary says oxygen uptake fell by 22.7%" | EurekAlert 1106353 | CONTRADICTED | The release says "air consumption decreased by 22.7%" (six divers; T-RO). Find the source that actually says oxygen, or drop the citation. | https://www.eurekalert.org/news-releases/1106353 |
| 86 | The PKU release claims the "world's first portable underwater exoskeleton system" | EurekAlert | PARTIAL | The phrase continues: the system "assists divers' knee movement". The knee qualifier narrows it, and it is consistent with the report's recommended claim. | EurekAlert 1106353 |
| 87 | Another study gives 28.9 N diver drag at 1 m/s | ResearchGate | UNVERIFIABLE | Not attempted beyond the notes: ResearchGate blocks automated reading. Find the DOI. | — |

## Table 12 conflicts: resolutions

| # | Conflict | Resolution with the best source | State |
|---|---|---|---|
| 1 | Wu pages 6364–6381 vs 6364–6383 | 6364–6383 (Crossref, publisher deposit) | Resolved |
| 2 | Wu first author | Xianda Wu (Crossref). SIAT's Wu Xinyu is last author on PEAKED and the Focus, so they are different people. | Resolved |
| 3 | PEAKED venue | Results in T-RO 41:2127–2143 (DOI Feb 2025); Sci. Robot. 11(119) eaed7305 is a Focus (21 Oct 2026) | Resolved |
| 4 | PEAKED metric, n, "40%" | n = 9 and all three percentages are in the T-RO abstract. The metric is "air consumption rate" (press: respiratory minute volume). 40% is not in the primary record; do not quote it. | Resolved; upgrade n = 9 to primary |
| 5 | DiveMate setting | 7 divers in an indoor pool; open water was 2 divers, 30 m target depth, Fuxian Lake; peer-reviewed in SmartBot 20 Oct 2026 | Resolved |
| 6 | Knee water load | Benchmark inputs verified: 0.88 kJ/m, efficiency 0.10, VO₂ fit, Zamparo, viscous hip load. Not verified: D = 115.7·V^1.57 and SWUM Ca 0.65. Zamparo is surface swimming, which widens the uncertainty. | Partly resolved |
| 7 | Diver drag 115.7 N vs 28.9 N at 1 m/s | Neither figure was reached in a primary source | Unresolved |
| 8 | "First underwater exoskeleton" | Earlier work verified: IHMC 2004, the PKU 2018 prototype, PKU T-MRB 2020, PEAKED (Feb 2025). PKU's own claim is knee-qualified. Keep the report's "first knee exoskeleton for diving with air outcomes". | Resolved |
| 9 | Air vs oxygen | Say "net air consumption". The cited EurekAlert release already says air, so fix the citation (row 85). | Resolved; citation wrong |
| 10 | Load cell SPS and rating | Datasheet scope (other agent) | Out of scope |
| 11 | Battery energy | Our arithmetic: 13 × 3.6 V × 2.6 Ah = 121.7 Wh; 48 V × 2.6 Ah = 124.8 Wh. The arithmetic is right. Cell identity needs the Wu full text. | Partly resolved |
| 12 | Minor specification disputes | Isaac Sim: 16 GB is the official minimum. Molinaro: 28 activities in the Nature paper (the 31 figure belongs to the Scherpereel dataset, not checked). Cybathlon 2024 3rd: ChiangMaiU; New Atlas's "KAIST 1st and 3rd" refers to 2020. Sublue Navbow+: 137 N (official). Halo: 2.6 kg frame vs 3.2 kg with harness, both without battery. M&M: 29.4% is the consistent CAGR. | Resolved, except the Scherpereel count |

## Better sources found

- **PEAKED n = 9:** the T-RO abstract (doi 10.1109/TRO.2025.3543264) replaces ScienceNet.
- **Su lab squat study:** Yu et al. 2025, *Ann Biomed Eng*, doi 10.1007/s10439-025-03696-0, replaces the bare NSF PAR link.
- **Boon 2025:** cite the RA-L DOI 10.1109/LRA.2025.3551543; the CDC stacks PDF is the author manuscript.
- **Luo 2024 methods** (8 h, RTX 3090, 208 muscles, thigh IMUs, pseudocode): the eScholarship author manuscript, https://escholarship.org/uc/item/6b18n7f7.
- **Molinaro 2024:** PubMed 39537888 instead of IDEAS/RePEc.
- **Vanderbilt actuator and thrust data:** Robotica 2024 is open access (doi 10.1017/S0263574724001231).
- **DiveMate:** the SmartBot abstract (doi 10.1002/smb2.70066) adds +42.9% travel distance per unit of gas.
- **Regulatory records from the FDA 510(k) database:** K260381 (Wandercraft Eve, 3 Aug 2026) and K201539 (Keeogo, 9 Sep 2020), instead of press or innolitics.
- **German Bionic insolvency:** the company release of 17 Nov 2025 (germanbionic.com) replaces deutsche-startups, which returned 403.
- **Company and press releases:** Lifeward IR release of 13 Mar 2025 (ReWalk 7); Ottobock newsroom of 3 Nov 2021 (suitX); Cyberdyne product page (HAL Single Joint).
- **Hypershell Halo masses:** Hypershell's own store pages (CA/UK) settle 2.6 vs 3.2 kg.
- **Sublue Navbow+ thrust:** Sublue's official compare page settles 137 N.
- **Open-source licences:** the ODrive README (legacy v3.x only open) and the VESC source headers (GPL-3.0+).
- **Cybathlon:** New Atlas shows the "KAIST 1st and 3rd" result belongs to the 2020 race, not 2024.
- **US Navy diving rates:** cite the official US Navy Diving Manual (NAVSEA SS521-AG-PRO-010) rather than the tpub mirror. I did not open the official PDF.
- **Scuba equipment market:** cite the Mordor Intelligence report page rather than Barchart, and note Mordor's own inconsistent endpoints.

## Not checked

- Wu full-text details (row 3).
- The Vanderbilt thesis embargo.
- The heise, SCMP and ScienceNet press items.
- Medicare K1007 ≈$91–95k.
- Keeogo's 40 N·m.
- The WIRobotics–Ottobock deal.
- CN110742776B and the other patents in Table 9 beyond the five listed.
- Huang 2022, Scheidl 2026, ExoKnee and Biosensors 2025 (Table 3).
- Scherpereel's 31 activities.
- The J Biomech 2026 flutter-kick study and the T-MECH 49.5% figure.
- Datasheet values (assigned to another agent).
