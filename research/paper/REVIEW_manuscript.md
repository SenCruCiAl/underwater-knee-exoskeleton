# Peer review: "Which Semiconductor Specifications Govern Exoskeleton Performance?"

Reviewed: `manuscript.docx` / `manuscript.pdf` (6 Dec 2026 build; the Desktop copy is byte-identical), 17 pages, 14 figures, 4 tables, 29 references + 22 datasheets.
Checked against: `experiments/REPORT_experiments.md`, `experiments/results/e5_log.txt`, `e6_log.txt`, `e5_robustness.json`. All 13 DOIs (Crossref) and 4 arXiv IDs (arXiv API) were resolved.
Scope: simulation-only paper. Missing hardware is **not** penalised; how carefully the simulation is presented as a prediction **is**.
Method: ECC `scholar-evaluation` rubric, extended with formatting and citation checks.

---

## Score: **6.0 / 10** (current draft)  →  about **7.5 / 10** possible after the revisions below

Verdict for a venue: **major revision**. The science is careful and honest. The draft is not submittable yet because of placeholders, reference formatting and template issues. Some headline claims also need narrowing.

## Score sheet

| # | Dimension | Weight | Score /10 | Weighted | Key evidence |
|---|---|---:|---:|---:|---|
| 1 | Problem, novelty, contribution | 10 % | 7.5 | 0.75 | A clear, testable question ("which specs actually matter"). Chip-in-the-loop for exos is uncommon. The platform is someone else's device (Wu et al.). |
| 2 | Literature and context | 10 % | 4.5 | 0.45 | Good on underwater exos. Missing the foundational control, sensing and GaN literature (see Citation audit). Five market reports in paragraph 1 add nothing. |
| 3 | Methodology / model fidelity | 15 % | 6.0 | 0.90 | Prescribed kinematics. Water load about 2× too high. Platform not checked against Wu's measured traces. First-order switching model. 1-D complementary filter. |
| 4 | Data, reproducibility | 10 % | 7.0 | 0.70 | Scripts, JSON and seeds are archived; the paper's numbers match `e5_log.txt` exactly. But the audit reruns (HX711 filter order, encoder noise/latency) are "scratch calculations", not archived. |
| 5 | Analysis and statistics | 10 % | 5.5 | 0.55 | Paired seed differences with t-CIs are good. But seeds only vary kick sequence and noise, not uncertain parameters. Eq. 3's constant k is fitted and checked on the same data. No global sensitivity analysis. |
| 6 | Results and interpretation | 15 % | 6.0 | 0.90 | Mechanisms are well explained. Several claims overreach or are partly true by construction (see M1–M4). |
| 7 | Limitations and threats to validity | 10 % | 8.5 | 0.85 | The strongest part: the S/L/D/P/M evidence classes, "upper bound" framing, and corrections that retract the −10 % torque claim. |
| 8 | Writing and structure | 10 % | 7.0 | 0.70 | Precise and readable. The repeated "Challenge. / Evidence." scaffold and the internal name "Simulation D" read as a lab report. |
| 9 | Formatting / journal readiness | 5 % | 3.5 | 0.18 | Author placeholders, `[Full title to be inserted]`, a DRAFT header, single column, 290-word abstract, equations typed as text. |
| 10 | Citations (accuracy and style) | 5 % | 4.0 | 0.20 | One author/title mismatch ([11]). Most entries lack titles. PubMed, PMC and NSF-PAR IDs used in place of DOIs. Internal file paths cited. MuJoCo paper not cited. |
| | **Total** | 100 % | | **6.0** | |

---

## Major issues (fix before submission)

**M1. The converter headline depends on the controller.** The HX711 overshoot happens only because Wu's iterative law samples force once per cycle at fixed key points. Under a continuous force loop the same converter fails differently (phase loss, Eq. 2). That case is derived but **never simulated**. The abstract's line "Converter latency, not resolution, decided force accuracy" is true *for this law*. Either:
- add one closed-loop run with a continuous PI force controller and the same converters, or
- state the restriction in the abstract and the title of Section IV-B.

The framing also leans on a strawman. Few designers would run a 10 SPS HX711 in a force loop, and nobody ranks ADCs for control on bits alone. Present 10 SPS as a failure boundary, not as evidence that "practice ranks by resolution".

**M2. The IMU result is partly true by model construction.** All five chips give the same 1.087° error, matching to the third decimal. That shows chip noise is negligible *in this model*:
- a 1-D complementary filter;
- bias instability assumed (10–20 °/h) for 4 of the 5 parts;
- no temperature-transient bias, vibration or magnetometer;
- a trigger that fires on a slow event near peak flexion.

Restate the result as a threshold, for example "chip noise below X °/s/√Hz is irrelevant for slow-event triggers". Add at least one fast-event detector (such as heel-strike-like detection or a gyro-peak trigger) to show where chip grade starts to matter. Report a CI for the 1.087° value.

**M3. The platform is not validated against [8].** The model is rebuilt from published parameters, but the paper never overlays its cable-force or knee-torque profile on the measured profiles in Wu et al. Even a qualitative overlay against their figure (peak timing, shape, amplitude) belongs in Methods. A sim-only paper needs this more than anything else. The fluid load is about 2× too high (Section III-A). E5 brackets it but does not fix it; consider calibrating drag so the 0.88 kJ/m power balance closes, and use that as the nominal case.

**M4. The E1 power budget does not add up and mixes comparisons.**
- Battery 19.04 W − mechanical 6.42 W − copper 7.43 W − inverter 1.12 W − ripple 1.07 W ≈ **3.0 W unaccounted for**. Add a full power-flow table: gearbox, clutch, quiescent electronics, regeneration.
- The "7.2 % saving" compares GaN at 40 kHz with silicon at 20 kHz. Lead with the equal-frequency number (3.9 %) and present 40 kHz as a design option.
- The 30 A transient occurs "at the actuator's 16 N·m limit", so it is set by a model saturation value. Say so, and show how the peak scales with that limit.
- The asymmetric dead times (200 ns vs 15 ns) drive much of the gap. The Limitations note one GaN drive using 100 ns; run that case.

**M5. Eq. 3 is fitted and checked on the same data.** k = 1.34 is fitted on 8–12 bits, and the law is then used as "validated". Hold out a resolution, or fit on seeds 1–3 and test on seeds 4–5. Chatter also depends on the 500 Hz velocity filter and on Kd, which were not swept.

**M6. Uncertainty covers seeds, not the uncertain parameters.** The CIs describe simulation stochasticity. The parameters that actually decide the conclusions are point values or ad-hoc reruns:
- Qrr at low current;
- convection coefficient h;
- HX711 filter order;
- motor inductance L and pole count;
- dead time.

Add a one-at-a-time tornado chart, or a Morris screening, for each headline metric. This is cheap given the 12-minute runtime.

**M7. Archive the audit reruns.** Section VI says the encoder noise and latency reruns and the HX711 filter-order reruns exist only as scratch calculations, yet they support claims in the abstract (the "upper bound") and in Table II. Add them to `run_experiments.bat` and to the results JSON before submission.

**M8. E7's generalisation is overstated in the abstract.** The abstract says the soft exosuit is "the only one where converter choice is critical". That claim rests on L-class evidence with estimated stride times, synthetic missions and Simulation D's bandwidth. Two of five classes publish no motor constants. Soften it to "predicted to be the most sensitive".

## Minor issues

- **m1.** The abstract says the results "contradict the figure-of-merit ranking in four places", but GaN still ranks first. The ranking holds; the size of the benefit is what is wrong. Reword this.
- **m2.** "76× the mean battery current" compares an AC phase-current amplitude with a DC battery current. That ratio is expected from power conservation at a low modulation index. Compare with the RMS phase current (4.57 A) instead.
- **m3.** Thermal: h = 500 and 10 W/m²K are assumed. Bracket them (water roughly 100–1000 W/m²K; still air 5–25 W/m²K), as was done for drag.
- **m4.** The 100 V transistors are oversized for the 22–24 V classes in E7. The paper admits this. Use 40–60 V parts there or drop that comparison.
- **m5.** Section II's drive survey has no method (search terms, sources, dates), and some entries rest on "community posts". Describe the method or move the survey to supplementary material.
- **m6.** Section IV-E's biomechanical numbers (−18 to −26 % peak demand) are off-topic for an electronics paper and invite comparison with [8]. Keep one sentence.
- **m7.** "Simulation D" is a lab-internal name. Call it "the simulation model" or give it a descriptive name.
- **m8.** Appendix C ("plates are evidence that each case ran") is not a convention reviewers accept as evidence. The screenshots include OS window chrome and text too small to read. Replace them with a Data/Code Availability statement, a Zenodo DOI and a supplementary video. Keep at most one clean render.

## Formatting checklist (IEEE Transactions style assumed)

| Item | Status |
|---|---|
| Author names and affiliations | ❌ placeholders |
| `[Full title to be inserted from IEEE Xplore.]` in ref [8] | ❌ (title is "An Underwater Exoskeleton for Scuba Diving: Reducing Air Consumption and Muscle Activation") |
| "DRAFT: simulation-based study" running header | ❌ remove |
| Two-column IEEEtran layout | ❌ single column |
| Title length | ⚠️ 26 words; aim for ≤15. For example: *"Which Chip Specifications Matter? Closed-Loop Co-Simulation of the Electronics of an Underwater Knee Exoskeleton"* |
| Abstract ≤ 250 words | ❌ 290 words |
| Equations as equation objects (OMML/LaTeX) | ❌ typed as text runs with sub/superscripts |
| Nomenclature/symbol table | ⚠️ missing; many symbols (G, J, Kd, τd, r) |
| Data and code availability, funding, CRediT contributions, conflict of interest | ❌ missing |
| Datasheet IDs continuous | ⚠️ D22 missing (D21 → D23) |
| Paper points to internal files (`validation/datasheet_audit.md`, `device_classes.json`) | ❌ replace with a repository DOI |
| Figure quality | ✅ main figures are clear, consistent and colour-blind safe. ⚠️ Appendix screenshots are not |
| Table captions above tables, figure captions below | ✅ |
| Units and SI style | ✅ consistent (N·m, SPS, W/m²K) |

## Citation audit

Resolved: all 13 DOIs and 4 arXiv IDs.

| Ref | Problem |
|---|---|
| **[11]** | ❌ **Mismatch.** The paper says "Z. Zhang et al., powered swimsuit". Crossref gives first author **Wang**, title "An Underwater Lower-Extremity Soft Exoskeleton for **Breaststroke** Assistance". Fix the authors and the description, and check the "three swimmers" claim. |
| [8] | Title placeholder (see the formatting table). |
| [1]–[7] | Press release plus five market reports. Off-thesis; keep one or none. |
| [9]–[29] | Most lack article titles, full initials, issue numbers or months. IEEE style needs: `A. B. Author et al., "Title," *Abbrev. J.*, vol., no., pp., Mon. Year, doi:`. |
| [20] | PubMed ID instead of a DOI (Molinaro et al., Nature 2024 has a DOI). |
| [22], [23] | NSF PAR IDs instead of venue and DOI. [23] has no year or venue. |
| [26], [27] | No pages or DOI; [27] gives a PMC ID. |
| [28] | MuJoCo docs only. **The MuJoCo paper is not cited**: Todorov, Erez & Tassa, IROS 2012. |
| [13], [15] | Preprints, correctly labelled ✅. The arXiv titles match the descriptions. |
| D1–D23 | No URLs or access dates in the paper; they are only in the internal audit file. |

**Missing literature a reviewer will expect:**
- Encoder quantisation and velocity estimation: Brown, Schneider & Mulligan, IEEE TIE 1992; Belanger, ICRA 1992.
- Quantisation and delay in haptic/force loops: Colgate & Schenkel 1997; Diolaiti et al., IEEE TRO 2006.
- Force control of series-elastic and cable actuators: Pratt & Williamson 1995; Vallery et al. 2008; Calanca, Muradore & Fiorini, IEEE/ASME TMECH 2016 (review).
- Soft-exosuit force control: Asbeck et al. 2015; Ding et al. 2016.
- IMU joint angles and soft-tissue artefacts: Seel, Raisch & Schauer 2014; Leardini et al. 2005. Complementary filters: Mahony et al. 2008; Madgwick 2011.
- GaN motor drives (peer reviewed, not only reference designs): Jones, Wang & Costinett, IEEE JESTPE 2016.
- Open exoskeleton and drive hardware: Azocar et al., Open-Source Leg, 2020.

*Note:* these are from memory. Verify each before citing.

## Patent consideration (important for your plan)

This paper publicly discloses design conclusions:
- ≥30 A phase rating;
- ≥320 SPS converter with sinc3/4 filter for fast pulses;
- IMU mounting and τ choices;
- 12–14-bit encoder selection.

Once it is published or posted as a preprint, it is **prior art against your own later patent**, and most jurisdictions outside the US give no grace period. If any of these choices will appear in the patent claims, **file a provisional application before submission or preprint**. Also keep the paper's device clearly described as Wu et al.'s design, so your own hardware's novel features are not disclosed here. (This is not legal advice; confirm with a patent attorney.)

## Recommended venue

- **As-is scope (sim-only, after fixes):** IEEE Access, Sensors (MDPI), Frontiers in Robotics and AI, or the IEEE BioRob / EMBC conferences.
- **Higher tier (IEEE TMRB, RA-L):** needs one cheap bench check. An HX711 vs ADS1220 load cell on a motor bench running the iterative law would turn the main S-class claim into hardware evidence without disclosing your patent hardware.

## Prioritised edit list

1. Fill the placeholders, remove the DRAFT header, move to the IEEEtran two-column template, cut the abstract to ≤250 words and shorten the title.
2. Fix [11] and fill [8]. Rewrite every reference in full IEEE style. Add the MuJoCo paper and the missing-literature set.
3. Add an overlay validating the platform against Wu et al.'s published force or torque profile (M3).
4. Add a continuous-force-loop case for E2 (M1) and a fast-event trigger for E3 (M2).
5. Close the E1 power budget; lead with the equal-frequency GaN comparison (M4).
6. Archive the audit reruns; add a tornado chart over the uncertain parameters (M6, M7).
7. Fit Eq. 3 on held-out data (M5). Soften the abstract's E7 and "contradict" claims (M8, m1).
8. Replace Appendix C with Data/Code Availability (Zenodo DOI) plus a supplementary video; add a nomenclature table.
9. File the provisional patent before submitting or posting a preprint.
