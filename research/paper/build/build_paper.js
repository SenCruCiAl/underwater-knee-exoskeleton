// Builds the manuscript:  node build_paper.js  ->  ../manuscript.docx
// Numbers in the text come from research/experiments/results/*.json (E1-E7) and research/paper/validation/*.md.
// Citations are written [@key] and numbered in order of first appearance (IEEE).
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, AlignmentType, HeadingLevel,
  WidthType, BorderStyle, ShadingType, PageNumber, Footer, TabStopType, SectionType,
  Math: OMath, MathRun, MathFraction, MathSubScript,
} = require("docx");

const FIG = path.join(__dirname, "..", "figures");
const REN = path.join(__dirname, "..", "renders");
const FONT = "Times New Roman";
// IEEE Transactions template: US Letter, 0.75 in top, 1 in bottom, 0.625 in sides, two 3.5 in columns 0.25 in apart
const MARGIN = { top: 1080, bottom: 1440, left: 900, right: 900 };
const PAGE_W = 12240 - 1800; // 10440 DXA full text width
const COL_GAP = 360;
const COL_W = (PAGE_W - COL_GAP) / 2; // 5040 DXA
const wide = (blocks) => ({ wide: blocks }); // spans both columns (own single-column continuous section)

// ------------------------------------------------------------------ references (validated: validation/source_validation.md)
const REFS = {
  // IEEE style; metadata checked against Crossref / arXiv / NSF PAR / PMC on 8 Dec. 2026
  wu: "X. Wu *et al.*, \"An underwater exoskeleton for scuba diving: Reducing air consumption and muscle activation through knee assistance,\" *IEEE Trans. Robot.*, vol. 41, pp. 6364–6383, 2025, doi: 10.1109/TRO.2025.3621405.",
  wang: "X. Wang, C. Chen, J. Sun, S. Du, Y. Ma, and X. Wu, \"System design of a soft underwater exosuit to reduce metabolic cost across multiple aquatic movements during diving,\" *IEEE Trans. Robot.*, vol. 41, pp. 2127–2143, 2025, doi: 10.1109/TRO.2025.3543264.",
  zhou: "Z. Zhou *et al.*, \"Improving human diving endurance with a field-deployable exoskeleton,\" *SmartBot*, Art. no. e70066, Oct. 2026, doi: 10.1002/smb2.70066.",
  koch: "A. Koch *et al.*, \"Diving ergospirometry with suspended weights: Breathing- and fin-swimming style matter,\" *Eur. J. Appl. Physiol.*, vol. 122, no. 11, pp. 2463–2473, Nov. 2022, doi: 10.1007/s00421-022-05009-y.",
  wangq: "Q. Wang *et al.*, \"An underwater lower-extremity soft exoskeleton for breaststroke assistance,\" *IEEE Trans. Med. Robot. Bionics*, vol. 2, no. 3, pp. 447–462, Aug. 2020, doi: 10.1109/TMRB.2020.2993360.",
  chenhu: "L. Chen and D. Hu, \"Study of a cable-driven hip swimming-assisted exoskeleton utilizing adaptive active control strategy,\" *J. Field Robot.*, vol. 42, no. 5, pp. 1874–1886, Aug. 2025, doi: 10.1002/rob.22484.",
  kutzke: "D. T. Kutzke and J. Sattar, \"Towards physical underwater robotic assistance for scuba diver movement in confined spaces,\" 2026, *arXiv:2610.01906*.",
  hypershell: "Hypershell, X Ultra S / Max S / Pro S release, PR Newswire, 20 May 2026 (manufacturer claims).",
  fda: "U.S. Food and Drug Administration, 510(k) database, K260381 (Wandercraft Eve, decision 3 Aug. 2026) and K201539 (Keeogo, 9 Sep. 2020).",
  mm: "MarketsandMarkets, exoskeleton market report, May 2025 (US$0.56 B in 2025 to US$2.03 B; 29.4 % CAGR by our arithmetic).",
  gvr: "Grand View Research, exoskeleton market report, Sep. 2026 (US$694.5 M in 2026 to US$1.79 B in 2033).",
  abi: "ABI Research, exoskeleton market forecast, 3Q 2025 (US$2.2 B by 2030).",
  fortune: "Fortune Business Insights, wearable robotic exoskeleton market, updated 16 Nov. 2026 (US$3.52 B in 2026).",
  coherent: "Coherent Market Insights, exoskeleton market, 2026 (US$5.08 B in 2026; 17.1 % CAGR 2026–2033).",
  joshi: "R. V. Joshi, J. An, I. Park, D. Lee, and I. Kang, \"Design and validation of a robotic knee exoskeleton with musculoskeletal simulation-derived biological torque control,\" 2026, *arXiv:2610.41981*.",
  scheidl: "M. A. Scheidl, K. Schuh, M. Sierotowicz, M. Betsch, and C. Castellini, \"EMG-controlled knee orthosis lowers effort in sit-to-stand,\" *Front. Robot. AI*, vol. 12, Art. no. 1732294, 2025, doi: 10.3389/frobt.2025.1732294.",
  shepherd: "M. K. Shepherd, D. D. Molinaro, G. S. Sawicki, and A. J. Young, \"Deep learning enables Exoboot control to augment variable-speed walking,\" *IEEE Robot. Autom. Lett.*, vol. 7, no. 2, pp. 3571–3577, Apr. 2022, doi: 10.1109/LRA.2022.3147565.",
  leepan: "U. H. Lee, C. W. Pan, and E. J. Rouse, \"Empirical characterization of a high-performance exterior-rotor type brushless DC motor and drive,\" in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2019, pp. 8018–8025, doi: 10.1109/IROS40897.2019.8967626.",
  nagaraja: "S. Nagaraja *et al.*, \"Effects of an active ankle exoskeleton on the walking biomechanics of healthy men,\" *Front. Bioeng. Biotechnol.*, vol. 13, Art. no. 1533001, Mar. 2025, doi: 10.3389/fbioe.2025.1533001.",
  nesler: "C. Nesler, G. Thomas, N. Divekar, E. J. Rouse, and R. D. Gregg, \"Enhancing voluntary motion with modular, backdrivable, powered hip and knee orthoses,\" *IEEE Robot. Autom. Lett.*, vol. 7, no. 3, pp. 6155–6162, Jul. 2022, doi: 10.1109/LRA.2022.3145580.",
  bae: "J. Bae *et al.*, \"A lightweight and efficient portable soft exosuit for paretic ankle assistance in walking after stroke,\" in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2018, pp. 2820–2827, doi: 10.1109/ICRA.2018.8461046.",
  lee18: "S. Lee *et al.*, \"Autonomous multi-joint soft exosuit with augmentation-power-based control parameter tuning reduces energy cost of loaded walking,\" *J. NeuroEng. Rehabil.*, vol. 15, Art. no. 66, 2018, doi: 10.1186/s12984-018-0410-y.",
  boon: "V. S. Boon *et al.*, \"The only way is up: Active knee exoskeleton reduces muscular effort in quadriceps during weighted stair ascent,\" *IEEE Robot. Autom. Lett.*, vol. 10, no. 5, pp. 4484–4491, May 2025, doi: 10.1109/LRA.2025.3551543.",
  yu: "S. Yu *et al.*, \"Controlling negative and positive power for efficiency enhancement and muscle strain mitigation during squatting with a portable knee exoskeleton,\" *Ann. Biomed. Eng.*, vol. 53, no. 6, pp. 1344–1358, Jun. 2025, doi: 10.1007/s10439-025-03696-0.",
  li: "M. Li *et al.*, \"Advances in wearable sit-to-stand exoskeleton designs: A systematic review and meta-analysis of assistive performance,\" *J. Bionic Eng.*, Nov. 2026, doi: 10.1007/s42235-026-01022-5.",
  luo: "S. Luo *et al.*, \"Experiment-free exoskeleton assistance via learning in simulation,\" *Nature*, vol. 630, no. 8016, pp. 353–359, Jun. 2024, doi: 10.1038/s41586-024-07382-4.",
  molinaro: "D. D. Molinaro, K. L. Scherpereel, E. B. Schonhaut, G. Evangelopoulos, M. K. Shepherd, and A. J. Young, \"Task-agnostic exoskeleton control via biological joint moment estimation,\" *Nature*, vol. 635, no. 8038, pp. 337–344, Nov. 2024, doi: 10.1038/s41586-024-08157-7.",
  todorov: "E. Todorov, T. Erez, and Y. Tassa, \"MuJoCo: A physics engine for model-based control,\" in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2012, pp. 5026–5033, doi: 10.1109/IROS.2012.6386109.",
  mujoco: "MuJoCo Documentation, \"Fluid forces.\" mujoco.readthedocs.io (accessed Dec. 2026).",
  pendergast: "D. Pendergast *et al.*, \"Energy balance of human locomotion in water,\" *Eur. J. Appl. Physiol.*, vol. 90, no. 3–4, pp. 377–386, Oct. 2003, doi: 10.1007/s00421-003-0919-y.",
  nakashima: "M. Nakashima, K. Satou, and Y. Miura, \"Development of swimming human simulation model considering rigid body dynamics and unsteady fluid force for whole body,\" *J. Fluid Sci. Technol.*, vol. 2, no. 1, pp. 56–67, 2007, doi: 10.1299/jfst.2.56.",
};
const order = [];
function cite(keys) {
  return keys.split(",").map(k => k.trim().replace(/^@/, "")).map(k => {
    if (!REFS[k]) throw new Error("unknown citation " + k);
    if (!order.includes(k)) order.push(k);
    return `[${order.indexOf(k) + 1}]`;
  }).join(", ");
}

// ------------------------------------------------------------------ helpers
// inline markup: *italic*, **bold**, _{sub}, ^{sup}, [@key,@key] citations
function runs(text, base = {}) {
  text = text.replace(/\[(@[^\]]+)\]/g, (_, k) => cite(k));
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\})/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), ...base, bold: true }));
    else if (t.startsWith("*")) out.push(new TextRun({ text: t.slice(1, -1), ...base, italics: true }));
    else if (t.startsWith("_{")) out.push(new TextRun({ text: t.slice(2, -1), ...base, subScript: true }));
    else out.push(new TextRun({ text: t.slice(2, -1), ...base, superScript: true }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}
const P = (t, o = {}) => new Paragraph({ children: runs(t), alignment: AlignmentType.JUSTIFIED,
  spacing: { after: 100, line: 252 }, indent: { firstLine: o.noIndent ? 0 : 240 } });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const H2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t)] });
// display equation as a Word (OMML) equation, centred in the column with a right-aligned number
const EQ = (n, ...math) => new Paragraph({ children: [new TextRun({ text: "\t" }), new OMath({ children: math }),
  new TextRun({ text: `\t(${n})` })],
  tabStops: [{ type: TabStopType.CENTER, position: COL_W / 2 }, { type: TabStopType.RIGHT, position: COL_W }],
  spacing: { before: 60, after: 100 } });
const mr = (t) => new MathRun(t);
const msub = (b, s) => new MathSubScript({ children: [mr(b)], subScript: [mr(s)] });
const mfrac = (num, den) => new MathFraction({ numerator: num, denominator: den });

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), data: b };
}
let figNo = 0;
function figure(file, caption, widthIn = 7.0) {
  const { w, h, data } = pngSize(file);
  let wpx = widthIn * 96, hpx = wpx * h / w;
  if (hpx > 8.0 * 96) { hpx = 8.0 * 96; wpx = hpx * w / h; } // keep a plate and its caption on one page
  figNo += 1;
  return [wide([
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 60 }, keepNext: true,
      children: [new ImageRun({ type: "png", data, transformation: { width: Math.round(wpx), height: Math.round(hpx) },
        altText: { title: `Fig. ${figNo}`, description: caption.replace(/\[@[^\]]+\]|\*/g, "").slice(0, 200), name: `fig${figNo}` } })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 180 },
      children: [new TextRun({ text: `Fig. ${figNo}. `, size: 16 }), ...runs(caption, { size: 16 })] }),
  ])];
}
const border = { style: BorderStyle.SINGLE, size: 4, color: "999999" };
const borders = { top: border, bottom: border, left: border, right: border };
let tabNo = 0;
const ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"];
function table(title, header, rows, widths0, note) {
  tabNo += 1;
  const sum0 = widths0.reduce((a, b) => a + b, 0);
  if (sum0 !== 9360) throw new Error(`table ${tabNo} widths sum to ${sum0}`); // authored for a 6.5 in text width
  const widths = widths0.map(w => Math.floor(w * PAGE_W / sum0));
  widths[widths.length - 1] += PAGE_W - widths.reduce((a, b) => a + b, 0);
  const total = PAGE_W;
  const cell = (t, i, hdr) => new TableCell({
    borders, width: { size: widths[i], type: WidthType.DXA },
    shading: hdr ? { fill: "E7E7E7", type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: 40, bottom: 40, left: 80, right: 80 },
    children: [new Paragraph({ children: runs(String(t), { size: 16, bold: !!hdr }) })] });
  const out = [
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 160, after: 20 }, keepNext: true,
      children: [new TextRun({ text: `TABLE ${ROMAN[tabNo - 1]}`, size: 16 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 80 }, keepNext: true,
      children: runs(title, { size: 16, smallCaps: true }) }),
    new Table({ width: { size: total, type: WidthType.DXA }, columnWidths: widths,
      rows: [new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, true)) }),
        ...rows.map(r => new TableRow({ cantSplit: true, children: r.map((t, i) => cell(t, i, false)) }))] }),
  ];
  out.push(new Paragraph({ spacing: { before: 40, after: 160 }, children: note ? runs(note, { size: 15 }) : [] }));
  return [wide(out)];
}

// ------------------------------------------------------------------ front matter
const C = [];
C.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 160 }, children: [new TextRun({
  text: "Which Semiconductor Specifications Govern Exoskeleton Performance? Mission-Profile Co-Simulation of the " +
    "Power, Sensing and Feedback Electronics of an Underwater Knee Exoskeleton, Extended to Five Other Exosuit Classes",
  size: 44 })] }));
C.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 },
  children: [new TextRun({ text: "[Author name(s)]", size: 22 })] }));
C.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 },
  children: [new TextRun({ text: "[Affiliation, address, e-mail]", italics: true, size: 18 })] }));

C.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 120 }, children: [
  new TextRun({ text: "Abstract—", bold: true, italics: true, size: 18 }),
  ...runs("Chip selection for wearable exoskeletons is usually argued from component figures of merit: lower " +
  "switching loss for gallium-nitride (GaN) transistors, more bits for load-cell converters, lower noise density for " +
  "inertial sensors and more counts per turn for encoders. This paper tests them inside an " +
  "exoskeleton's closed control loop. A MuJoCo model of a " +
  "published cable-driven underwater knee exoskeleton was run with datasheet-based models of four power transistors, " +
  "six delta-sigma converter configurations, five inertial sensors and five encoder resolutions, under five to ten " +
  "random seeds and eight water-load scalings, including a load calibrated to a published fin-swimming power " +
  "balance. GaN cut inverter loss by an estimated 2.4–4.8× but battery power by only about " +
  "4–7 %, because the inverter is a small share of the electrical budget. Under the once-per-cycle force law, converter " +
  "latency, not resolution, decided force accuracy: a 10 samples-per-second (SPS) bridge converter drove the true peak cable force from 155.9 ± 3.7 N " +
  "to an upper bound of 268.3 ± 7.1 N (mean ± 95 % CI), past the 250 N design load, while converters at 320 SPS or " +
  "faster stayed within 0.4 N. Five inertial sensors, from legacy consumer to industrial grade, gave the " +
  "same 1.087° knee-angle error in a planar complementary filter; fusion time constant and mounting set it. Encoder resolution stopped " +
  "mattering above 12 bits. Reduced-order laws validated against the closed loop carry these results to five other " +
  "exoskeleton classes; only the cable-driven soft exosuit, whose force pulses rise in about 80 ms, makes converter " +
  "choice critical. Results are simulation predictions unless a datasheet or publication is cited.", { size: 18 })] }));
C.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 240 }, children: [
  new TextRun({ text: "Index Terms—", bold: true, italics: true, size: 18 }),
  new TextRun({ text: "Exoskeleton, exosuit, gallium nitride, delta-sigma ADC, MEMS IMU, magnetic encoder, motor " +
    "drive, co-simulation, MuJoCo, underwater robotics.", size: 18 })] }));

const FRONT_N = C.length; // title block spans both columns

// ------------------------------------------------------------------ I. Introduction
C.push(H1("I. Introduction"));
C.push(P("A powered exoskeleton depends on a short chain of semiconductor devices: a three-phase inverter that " +
  "commutates the actuator, a bridge converter or current sensor that measures the assistance, inertial sensors that " +
  "detect the gait or kick phase, and an encoder that closes the motor's position or velocity loop. The products " +
  "built on that chain now range from consumer hip units rated at 18–22 N·m and 800–1,000 W [@hypershell] to " +
  "clinical systems cleared through the U.S. 510(k) route [@fda]. Published market estimates differ by almost an " +
  "order of magnitude, from US$0.56 billion for 2025 [@mm] through US$0.69 billion [@gvr], US$2.2 billion by 2030 [@abi] and US$3.52 billion " +
  "[@fortune] to US$5.08 billion for 2026 [@coherent], largely because of differences in scope. Such a spread is a " +
  "reason not to justify component choices by market size. This paper asks a narrower and testable question: which " +
  "semiconductor specifications actually move the performance of an exoskeleton, and which only look decisive on a " +
  "datasheet?"));
C.push(P("The question is sharpest underwater. Wu *et al.* [@wu] reported a cable-driven knee exoskeleton that reduced " +
  "the net air consumption of six experienced divers by 22.7 ± 10.0 % against diving without the device. Wang *et al.* " +
  "[@wang] reported air-consumption-rate reductions of 18.35–29.77 % across three underwater tasks with nine " +
  "participants using a soft lower-limb exosuit, and Zhou *et al.* [@zhou] reported a 47.0 % reduction in net gas use " +
  "with seven divers using a rigid hip device. Earlier aquatic devices were a soft lower-extremity exoskeleton for " +
  "breaststroke tested on three swimmers [@wangq] and a cable-driven hip exoskeleton for elite swimmers [@chenhu]; a diver propulsion aid using " +
  "tank-mounted thrusters [@kutzke] shows that the alternative to wearable assistance is still being explored. The " +
  "knee is a relevant target because inexperienced divers shift from a hip-driven to a knee-and-calf kicking style and " +
  "consume more gas at the same load (31.5 against 23.7 L/min) [@koch]. None of these studies isolates the " +
  "electronics. Underwater operation adds sealed capsules, cold water and poorly known hydrodynamic loads, and it is " +
  "commonly assumed that these conditions make thermal design harder and favour premium components. This paper " +
  "treats that assumption as a hypothesis to be tested."));
C.push(P("The study rebuilds the device of [@wu] as a MuJoCo simulation (Simulation D) from its published parameters " +
  "and controller, and then places datasheet-based models of real chips in the loop. Wu *et al.* is therefore the " +
  "main reference for the platform, but none of the conclusions rests on its outcome data: each electronic claim " +
  "below is argued from the simulation, from component datasheets or from independent literature, and each carries " +
  "an explicit evidence class. The contributions are (i) a closed-loop, mission-profile evaluation of power " +
  "transistors, bridge converters, inertial sensors and encoders in one exoskeleton model, with seed and water-load " +
  "uncertainty; (ii) reduced-order laws, checked against the closed loop, that predict the effect of converter latency " +
  "and encoder quantisation without a full model; (iii) the application of those laws to five other exoskeleton " +
  "classes; and (iv) an audited provenance table for every datasheet and database used (Appendix A)."));

// ------------------------------------------------------------------ II. Background
C.push(H1("II. Semiconductor Content of Current Exosuits"));
C.push(P("Land exoskeletons now report consistent physiological benefits. A knee device on the AK80-9 actuator " +
  "reduced the biological knee moment in squatting by 21.5 % [@joshi]; a knee exoskeleton reduced average peak " +
  "quadriceps EMG by 32 % [@boon]; a squat-assist knee device reduced metabolic cost by 12.8 % and knee-extensor EMG " +
  "by 39–43 % [@yu]; and a meta-analysis of 54 sit-to-stand designs found a 20.79 % overall EMG reduction with no " +
  "significant association between device weight and efficacy [@li]. Controllers trained in simulation have reduced " +
  "metabolic cost by 24.3 % in walking using only thigh-mounted inertial sensors [@luo], and a learned joint-moment " +
  "estimator generalised across 28 activities [@molinaro]. These outcomes depend on sensing and actuation, but none of " +
  "the studies reports how its chip choices affected the result."));
C.push(P("Across the classes examined here, the actuator is a brushless motor with a reduction stage, and the " +
  "semiconductor chain differs mainly in how torque is sensed. Quasi-direct-drive knees on the CubeMars AK80-9 " +
  "[@joshi, @scheidl], ankle exoskeletons of the ExoBoot class built on the T-motor U8-KV100 [@shepherd, @leepan, " +
  "@nagaraja], the M-BLUE hip [@nesler] and the DiveMate underwater hip [@zhou] estimate torque from motor current. " +
  "Only the cable-driven soft exosuits [@bae, @lee18] and the Wu knee [@wu] place a load cell in the force loop, and " +
  "the soft-exosuit papers do not name their converter. Every class that names an inertial sensor uses a module or " +
  "consumer MEMS part (Xsens MTi-3, TDK ICM-20948, LORD 3DM-GX5-25, MPU-9250 or BNO08X)."));
C.push(P("Two design positions follow from component figures of merit. The first is that wide-bandgap transistors " +
  "materially extend the runtime of battery-powered robots because they switch with less loss; GaN devices do have " +
  "far lower gate and output charge and no reverse-recovery charge [D1]–[D4]. The second is that measurement quality " +
  "scales with converter resolution and sensor grade. Current practice reflects neither. In a survey of documented " +
  "open and research motor drives (ODrive v3.6, VESC 6, mjbots moteus r4.11, SimpleFOC boards, Dephy FlexSEA), every " +
  "named power switch is a silicon MOSFET, typically driven by a TI DRV83xx-family gate driver; no exoskeleton drive " +
  "using GaN was found, and GaN appeared only in robotics reference designs [D6], [D7]. No exoskeleton in the survey " +
  "used the low-cost HX711 bridge converter. Several drive-chip identifications rest on community posts and are " +
  "treated as leads rather than facts. Sections IV and V test whether practice is right to diverge from the " +
  "figure-of-merit view."));

// ------------------------------------------------------------------ III. Methods
C.push(H1("III. Methods"));
C.push(H2("A. Simulation Platform"));
C.push(P("Simulation D is a MuJoCo [@todorov] 3.14 model of a diver's legs and the exoskeleton of [@wu]: a 48 V, 124.8 Wh " +
  "battery, a brushless motor with a 6:1 reduction and spool, Bowden cables (10 kN/m stiffness, 0.8 efficiency) and a " +
  "knee pulley of 43.5 mm radius (Fig. 1). Physics runs at 0.5 ms and the assist controller at 200 Hz. Knee " +
  "kinematics follow a prescribed flutter-kick trajectory through a stiff servo whose torque is taken as the muscle " +
  "demand, so assistance appears as a reduction of that demand. The leg, wrap, shank and fin bodies use MuJoCo's " +
  "ellipsoid fluid model, which includes blunt and slender drag, angular drag, Kutta and Magnus lift, and added mass. " +
  "This is not a computational fluid-dynamics solution, and the MuJoCo documentation notes that its drag terms need " +
  "tuning to each problem [@mujoco]. A published fin-swimming cost of 0.88 kJ/m at an overall efficiency of 0.10 " +
  "[@pendergast] gives the whole diver about 38 W of mechanical output at the 0.457 m/s of [@wu]. With default " +
  "coefficients, one knee alone dissipates about 36 W, so the load is about twice the largest value the balance allows. " +
  "Experiment E9 therefore calibrates it. It sets added mass to the measured limb coefficient of 0.65 [@nakashima] and " +
  "solves for the drag scaling at which the net knee-servo power, which equals the knee's hydrodynamic dissipation " +
  "under periodic prescribed kinematics, is 19 W per knee, so that both knees use the whole budget (drag ×0.44, the " +
  "nominal load for E9), or 9.5 W per knee, an assumed half share (drag ×0.12, the low load). Section IV-E repeats the " +
  "key experiments at both loads and over the E5 band. Against the published values of [@wu], the model " +
  "reproduces the 99.01 mm moment arm of the knee pulley (99.00–99.01 mm over 10–70°), a peak assist torque of " +
  "0.205 N·m/kg at about 18 % of the kick and a trigger at 89.3 % of the previous kick (published: about 0.205 N·m/kg, " +
  "18 % and 90 %). These are scalar checks; the simulated cable-force and knee-torque time histories have not been " +
  "overlaid on the measured ones, so the platform is validated in its design targets, not in its waveforms."));
C.push(P("The controller reproduces the published logic of [@wu]. A kick is triggered when the knee angle lies between " +
  "45° and 75° and its slope over two samples is below 1°, with a 1 s refractory period. The force is set by an " +
  "iterative law (Eqs. 1–4 of [@wu]) that samples the measured cable force once per cycle at key points of 10, 30 and " +
  "55 % of the kick and drives each sample towards 0.1·*F*_{pk}, *F*_{pk} and 0.1·*F*_{pk} with gain 30, for a target " +
  "*F*_{pk} = 160 N. This once-per-cycle sampling is how converter latency enters the loop."));
C.push(...figure(path.join(FIG, "fig01_system.png"),
  "Simulated device and electronic chain. (a) Offscreen MuJoCo render of Simulation D at the peak cable force of a " +
  "steady-state kick (seed 1, kick 44, 171.2 N true cable force). (b) The semiconductor chain and the experiment that " +
  "probes each element. Evidence class: simulation."));
C.push(H2("B. Chip Models"));
C.push(P("**Power stage (E1).** The logged motor torque and speed over the last 20 kicks drive a three-phase inverter " +
  "model. It includes conduction loss with the temperature coefficient of the on-resistance, hard-switching overlap " +
  "from the switching charge, output-charge (*Q*_{oss}) loss, reverse-recovery (*Q*_{rr}) loss, dead-time conduction " +
  "and gate-drive loss, plus motor ripple copper loss. Device values for the Infineon BSC035N10NS5 and TI CSD19531Q5A " +
  "silicon MOSFETs and the EPC2218 and EPC2302 GaN transistors come from their datasheets [D1]–[D4]. Dead times are " +
  "200 ns for silicon (a DRV8353 setting [D5]) and 15 ns for GaN (TI reference designs [D6], [D7]). A three-node " +
  "thermal network (junction, board, aluminium capsule, surroundings) is evaluated in pool water at 27 °C, open water " +
  "at 10 °C and still air at 35 °C, with assumed convection coefficients of 500 and 10 W/m²K."));
C.push(P("**Load-cell converter (E2).** The cable force feeds a FUTEK LSB210 bridge model [D8], [D9] and a sinc^{N} " +
  "delta-sigma converter with the output data rate (ODR), filter order and input noise of the HX711 at 10 and 80 " +
  "samples per second (SPS) [D10], the NAU7802 at 320 SPS [D11], the ADS1220 at 1 and 2 kSPS [D12] and the ADS131M04 " +
  "at 4 kSPS [D13]. The converter's delay is approximately *N*/(2·ODR) of filter group delay plus a mean hold of " +
  "0.5/ODR. A 3 N cold-water zero shift, from the cell's zero temperature coefficient, is tested separately. The " +
  "HX711 datasheet does not publish its decimation filter; the fourth order used here is inferred from its 400 ms " +
  "settling specification, and the audit in Section IV-B shows that this makes the HX711 result an upper bound."));
C.push(P("**Inertial sensors (E3).** Thigh and shank sensors are modelled with each part's datasheet noise density, " +
  "bias and range (Xsens MTi-3, TDK ICM-42688-P, ST LSM6DSV16X, Bosch BMI270, TDK MPU-6050 [D14]–[D18]) and fused by " +
  "a complementary filter that sees the true dynamic acceleration of each segment. The fusion time constant τ is swept " +
  "from 0.1 to 2 s, and a 5° slow soft-tissue error represents motion of the strap mounting."));
C.push(P("**Encoder (E4).** The drive's 41 Hz position loop reads a rotor angle quantised to 8–24 bits per turn and " +
  "differentiates it through a 500 Hz velocity filter. Torque chatter is the RMS of the motor torque minus its " +
  "20-sample moving average. The datasheet noise and read latency of real magnetic encoders [D19]–[D21] are not part " +
  "of E4; they are rerun in E8 (Section IV-D)."));
C.push(H2("C. Statistics, Robustness and Reduced-Order Laws"));
C.push(P("Each case runs for 120 s and is summarised over its last 20 kicks. Experiment E5 repeats the key E2–E4 cases " +
  "with five random seeds, which vary the kick sequence and sensor noise. It reports the mean with a 95 % confidence " +
  "interval from the *t* distribution, together with the paired difference against each experiment's reference on " +
  "the same seed. E5 also scales the drag coefficients (×1, ×0.75, ×0.5) and the added mass (×1, ×0.65) of the leg and " +
  "fin bodies, with three seeds each. Experiment E6 derives a reduced-order law for each sensing link from a single " +
  "ideal-sensor run and checks it against the closed loop; E7 applies the laws to other exoskeleton classes. E8 " +
  "archives the single-seed reruns of the datasheet audit: the HX711 filter order and the encoder noise and read delay. " +
  "E9 reruns the E1 and E2 cases with ten seeds at the two calibrated water loads, and tests Eq. (3) out of sample on " +
  "five new seeds and on two resolutions (9 and 11 bits) never used for fitting."));
C.push(P("The converter law follows from the force iteration. If the cable-force pulse keeps its shape and only scales, " +
  "the iteration converges where the reading at the key instant equals the target. The true peak under any converter " +
  "is then"));
C.push(EQ(1, msub("F", "pk,adc"), mr("="), msub("F", "pk,ideal"), mfrac([msub("r", "ideal")], [msub("r", "adc")])));
C.push(P("where *r* is the reading at the key instant divided by the true peak. For feedback force control, a converter " +
  "delay *τ*_{d} costs 360·*f*_{c}·*τ*_{d} degrees of phase at crossover frequency *f*_{c}, so the highest crossover " +
  "for a phase budget Δφ is", { noIndent: true }));
C.push(EQ(2, msub("f", "c,max"), mr("="), mfrac([mr("Δφ")], [mr("360"), msub("τ", "d")])));
C.push(P("For the encoder, a quantisation step *q*_{out} = 2π/(2^{b}·*G*) at the joint, seen through a position loop " +
  "with *K*_{p} = *J*_{out}ω_{n}^{2} and *K*_{d} = 1.4·*J*_{out}ω_{n}, where *J*_{out} = *G*^{2}*J*_{rotor} + " +
  "*J*_{link}, gives a torque chatter of order", { noIndent: true }));
C.push(EQ(3, msub("τ", "chatter"), mr("≈"), mr("k"), msub("K", "d"), mfrac([msub("q", "out")], [mr("Δt")])));
C.push(P("where Δ*t* is the differentiation interval and *k* is a calibration constant fitted to E5 (Section IV-F). " +
  "Because *K*_{d}·*q*_{out} is proportional to (*G*^{2}*J*_{rotor} + *J*_{link})/*G*, chatter at a fixed loop " +
  "bandwidth is smallest at *G*^{*} = (*J*_{link}/*J*_{rotor})^{1/2} and grows roughly in proportion to *G*·*J*_{rotor} " +
  "above it.", { noIndent: true }));
C.push(H2("D. Evidence Classes"));
C.push(P("Each claim in Sections IV and V is labelled with the strongest evidence available: **S**, simulation only " +
  "(this work); **L**, derived from a reduced-order law checked against the closed loop; **D**, component datasheet; " +
  "**P**, peer-reviewed or preprint literature; and **M**, market or manufacturer material (Appendix B). Claims " +
  "labelled S or L are predictions for hardware, not measurements of it. The datasheets and databases are listed with " +
  "revision and audit status in Appendix A; renders of every simulated case are in the repository."));

// ------------------------------------------------------------------ IV. Results
C.push(H1("IV. Results"));
C.push(H2("A. Power Stage: The Inverter Is Not Where the Energy Goes (E1)"));
C.push(P("*Challenge.* GaN transistors are promoted for motor drives on the strength of their switching figures of " +
  "merit, and it is often inferred that they extend runtime. *Evidence.* Over the kick mission the drive's mean " +
  "mechanical output was 6.42 W and its copper loss 7.43 W. In pool water the silicon BSC035N10NS5 inverter lost " +
  "1.12 W at 20 kHz and 2.03 W at 40 kHz and the CSD19531Q5A 1.52 W and 2.63 W, while the GaN EPC2218 lost 0.37 W and " +
  "0.54 W and the EPC2302 0.42 W and 0.73 W (Fig. 2b). At 40 kHz the largest silicon loss term was reverse recovery " +
  "(Fig. 2c), which GaN does not have. Battery power is the sum of mechanical output, motor copper " +
  "loss, motor ripple loss, inverter loss and an assumed 3.0 W for the control electronics; for silicon at 20 kHz this " +
  "is 6.42 + 7.43 + 1.07 + 1.12 + 3.00 = 19.04 W. At an equal 20 kHz, GaN lowered battery power by 3.9 %. Because its " +
  "loss stays low at higher frequency, where the motor ripple loss falls, GaN at 40 kHz reached 17.66 W, 7.2 % below " +
  "silicon at 20 kHz; this second figure compares two operating points, not two devices at one point. Over the six water-load cases and three seeds of E5, the " +
  "same comparison gave 19.67–19.80 W against 18.29–18.41 W (7.0 %). The datasheet audit qualifies the inverter " +
  "ratio. The silicon *Q*_{rr} values are specified at 50 A and 16 A with fast current edges, far above the few " +
  "amperes of most of the mission, and the plausible range of *Q*_{rr} moves the 40 kHz loss ratio from 3.7× to " +
  "between 2.4× and 4.8× and the battery saving to 0.8–1.1 W. GaN wins in every case, but by a system margin of " +
  "roughly 4–7 %, not by the multiple its device figures suggest (S, D)."));
C.push(P("*Challenge.* Drives are often sized on continuous or average current. *Evidence.* The phase current reached " +
  "30.0 A when the motor braked at the end of the cable rewind, at the actuator's 16 N·m limit, and stayed above 90 % " +
  "of that value for about 1 ms; its mission RMS was 4.57 A. The mean battery current was 0.3–0.4 A, so the " +
  "transistors, current sensing and protection must be rated for a transient about 76 times the mean battery " +
  "current. The modulation index never exceeded 0.50, which leaves voltage headroom (Fig. 2a; S)."));
C.push(P("*Challenge.* Underwater operation is expected to make thermal management harder. *Evidence.* In pool and open " +
  "water the capsule stayed within 1 °C of the water, and even at 100 kHz the hottest junction ran at most 3.8 K above " +
  "the water with GaN and 15.5 K with silicon. The worst case was the bench in still air at 35 °C, where the capsule " +
  "reached 56–66 °C and a silicon junction 81.6 °C at 100 kHz (Fig. 2d). For a sealed underwater exoskeleton, the " +
  "thermal design case is therefore dry testing, not diving (S; the convection coefficients are assumed)."));
C.push(...figure(path.join(FIG, "fig02_power_stage.png"),
  "Power stage over the kick mission (E1). (a) Phase-current amplitude and 48 V battery current for two kicks; the " +
  "30 A peak occurs at the end of the cable rewind. (b) Mean inverter loss against switching frequency in pool water " +
  "for two silicon MOSFETs and two GaN transistors. (c) Loss composition at 40 kHz. (d) Peak junction temperature rise " +
  "at 40 kHz by environment, with the capsule temperature. Evidence class: simulation with datasheet device values."));

C.push(H2("B. Load-Cell Converter: Latency, Not Resolution, Under an Iterative Force Law (E2)"));
C.push(P("*Challenge.* Converters are commonly ranked by resolution and noise. *Evidence.* All the converters tested " +
  "deliver 24-bit words, and their noise is small against a 160 N target, yet their closed-loop outcomes differ by more " +
  "than 100 N (Fig. 3). Over five seeds, the true peak cable force was 155.9 ± 3.7 N with an ideal sensor. The NAU7802 " +
  "at 320 SPS and the ADS1220 at 1 kSPS changed it by +0.40 ± 0.12 N and −0.17 ± 0.13 N (paired differences), and the " +
  "HX711 at 80 SPS by +3.47 ± 0.37 N. The HX711 at 10 SPS drove it to 268.3 ± 7.1 N (+112.4 ± 8.3 N), above the 250 N " +
  "design load, and raised the assist torque from 0.193 to 0.332 N·m/kg. Fig. 3a shows the mechanism: at the 30 % key " +
  "point the slow converter still reports the rising edge, so the iteration of [@wu] reads a low force and raises its " +
  "command every cycle until the stale reading matches the target. The render evidence captures the same instant in " +
  "all four cases (Appendix C); at the HX711 case's true peak of 272.6 N its reading was 124.9 N. Because the HX711 " +
  "filter is unpublished, E8 reran the case with filter orders 1 and 2 and obtained 171 N and 189 N against " +
  "154 N for the ideal sensor on the same seed. A 10 SPS converter therefore overshoots for every filter order " +
  "(by at least 11 %), and 268 N is the upper bound (S, D)."));
C.push(P("A cold-water zero shift of 3 N, a static error, moved the force by −3.82 ± 0.38 N, an order of magnitude less " +
  "than the latency error of the slow converter. Equation (1), computed from a single ideal run, predicted every " +
  "closed-loop result at 80 SPS or faster within 0.5 %, and the HX711 at 10 SPS within −7.9 % (Fig. 3c; L)."));
C.push(...figure(path.join(FIG, "fig03_loadcell_adc.png"),
  "Load-cell converter (E2). (a) True cable force and the reading the controller receives, ideal sensor against the " +
  "HX711 at 10 SPS, last two kicks of seed 1. (b) Converged true peak force, mean ± 95 % CI over five seeds. (c) " +
  "Reduced model of Eq. (1) against the closed loop (seed 1). The HX711 10 SPS values use a fourth-order filter and are " +
  "an upper bound. Evidence class: simulation."));
C.push(P("Fig. 4 generalises the result. Passing raised-cosine force pulses through the same converter filters shows " +
  "that the under-read at the peak is governed by the ratio of pulse rise time to converter delay. For the knee's " +
  "0.64 s rise the HX711 at 80 SPS under-reads the peak by 0.6 %, but at 10 SPS by 33 % in open loop; for a rise of " +
  "about 80 ms the 80 SPS setting already misses 31–34 %. For feedback force control, Eq. (2) limits the crossover for " +
  "20° of phase loss to 0.22 Hz at 10 SPS, 1.8 Hz at 80 SPS, 7.1 Hz for the NAU7802 at 320 SPS and 56–111 Hz for the " +
  "ADS1220 and ADS131M04 (L)."));
C.push(P("The closed-loop overshoot is specific to controllers that sample the force at fixed instants of the cycle, as " +
  "the iterative law of [@wu] does: there, latency becomes a force error that the loop itself creates. Under a " +
  "continuous force loop, latency instead costs phase margin and, beyond the crossover limits of Eq. (2), stability. " +
  "Those limits are analytical (L); a continuous force controller was not simulated, so the size of the error it " +
  "would see with each converter is not claimed here."));
C.push(...figure(path.join(FIG, "fig04_adc_map.png"),
  "Converter latency map (E6, E7). (a) Peak under-read of each converter configuration against the full rise time of " +
  "a raised-cosine force pulse (fall = 0.4 × rise, 20 conversion-grid phases), with the pulse rise of each exoskeleton " +
  "class marked. (b) Delay and the highest force-loop crossover for 20° phase loss, Eq. (2). Evidence class: " +
  "law-derived; class pulse timings are partly estimated (Table I)."));

C.push(H2("C. Inertial Sensors: The Filter and the Strap, Not the Chip (E3)"));
C.push(P("*Challenge.* Sensor grade, expressed as noise density and bias stability, is assumed to drive the quality of " +
  "gait-event detection. *Evidence.* At a fusion time constant of 0.5 s, all five sensors, from the legacy MPU-6050 to " +
  "the Xsens MTi-3 module, gave the same knee-angle error of 1.087° RMS on seed 1 (over five seeds, 1.108 ± 0.023° for the ICM-42688-P and " +
  "1.107 ± 0.023° for the MPU-6050), while moving τ from 0.1 to 2 s changed it " +
  "from 2.83° to 0.41° (Fig. 5a). The error comes from the dynamic acceleration that the complementary filter mistakes " +
  "for gravity, which is the same for every chip. The trigger spread was 0.275 ± 0.028 % of the kick for the " +
  "ICM-42688-P and 0.276 ± 0.029 % for the MPU-6050 over five seeds, and cold water had no effect. A 5° slow " +
  "soft-tissue error did matter: it raised the knee-angle error to 5.0–5.5° and the trigger spread to 5.1 ± 5.7 %, " +
  "with seed values from 2.6 % to 13.3 %, although no kick was missed or triggered twice (Fig. 5b). An apparent 10 % " +
  "loss of assist torque on one seed did not generalise: over five seeds the torque was 0.192 ± 0.023 N·m/kg against " +
  "0.193 N·m/kg with a rigid mount (Fig. 5c). Mounting and filter design therefore deserve the engineering effort that " +
  "usually goes into sensor upgrades (S). The result is bounded by the model. The filter is planar; the bias " +
  "instability of the four consumer parts, which their datasheets do not specify, is assumed (10–20 °/h); and the " +
  "trigger fires on a slow event near peak flexion. The result therefore shows that chip noise at these levels is " +
  "negligible beside dynamic-acceleration error for such a trigger. It does not show that sensor grade is irrelevant " +
  "for fast-event detection, for three-dimensional orientation or under vibration and temperature transients, none of " +
  "which was modelled."));
C.push(...figure(path.join(FIG, "fig05_imu.png"),
  "Inertial sensors (E3). (a) Knee-angle RMS error against fusion time constant for the best and the oldest part; all " +
  "five parts coincide. (b) Trigger spread and (c) peak assist torque, rigid mount against a 5° soft-tissue error, " +
  "mean ± 95 % CI with individual seeds. Evidence class: simulation."));

C.push(H2("D. Encoder: Resolution Saturates at 12 Bits (E4)"));
C.push(P("*Challenge.* Higher encoder resolution is generally treated as better. *Evidence.* Quantisation added torque " +
  "chatter in quadrature with the 1.390 ± 0.019 N·m baseline: 1.69 N·m at 8 bits, 0.58 N·m at 10 bits, 0.14 N·m at 12 " +
  "bits and 0.03 N·m at 14 bits over five seeds. It cost +12.4 %, +1.4 %, +0.1 % and 0.0 % extra motor energy, and the " +
  "cable force stayed at 155.9 N for every resolution (Fig. 6). Beyond 12 bits, more counts per turn buy nothing " +
  "measurable in this loop (S). The E8 reruns (seed 1) identify what does matter there. The AS5047P's datasheet angle " +
  "noise of 0.068° RMS, drawn at every physics step, adds 0.64 N·m of chatter in quadrature and +4.5 % energy, more " +
  "than four times the 12-bit quantisation effect; a 0.5 ms read delay adds 0.58 N·m and +4.1 % energy; and an AS5600 " +
  "at its slowest filter setting, modelled as a 2 ms delay, costs +9.3 % energy [D19], [D20]. Above 12 bits, encoders " +
  "should be selected on noise and latency, not resolution (S, D)."));
C.push(...figure(path.join(FIG, "fig06_encoder.png"),
  "Encoder quantisation (E4). (a) Added torque chatter (quadrature over the 24-bit baseline, mean ± 95 % CI over five " +
  "seeds) against the uncalibrated noise law of Eq. (3). (b) Extra motor energy against 24 bits. Evidence class: " +
  "simulation and law-derived.", 4.8));

C.push(H2("E. Robustness to Seed and Water Load (E5)"));
C.push(P("The water load is the least certain input to the model. Across all six drag and added-mass combinations, the " +
  "peak phase current stayed at 30.02 A, battery power varied by less than 1 %, the ideal-sensor force stayed near " +
  "157 N, and the HX711 at 10 SPS overshot to 265–270 N, about 70 % above the ideal sensor, in every case (Fig. 7). " +
  "The water load changed the biomechanical outcome, not the electronic one. The reduction of peak knee-extensor demand " +
  "ranged from −17.9 ± 1.5 % at full drag to −25.6 ± 1.9 % at half drag with 0.65 added mass, and the reduction of " +
  "average demand from −26.4 % to −41.0 %. These figures are not comparable to the air-consumption outcomes of [@wu] " +
  "and are not offered as a validation of them. A diagnostic run also traced the lower force of the original 60 s " +
  "encoder runs to run length: 144.2 N at 60 s with or without quantisation, against 155.9 N at 120 s (S)."));
C.push(P("At the power-balance-calibrated loads of E9 (ten seeds each), the electronic results were unchanged. At the " +
  "nominal load (drag ×0.44, added mass ×0.65), the ideal sensor gave 155.9 ± 2.0 N and the HX711 at 10 SPS " +
  "266.1 ± 6.1 N (+110.2 ± 5.6 N paired), the HX711 at 80 SPS +3.0 ± 0.2 N, and the converters at 320 SPS and 1 kSPS " +
  "+0.28 ± 0.07 N and −0.22 ± 0.09 N. The low load (drag ×0.12) gave the same values within their intervals. Peak " +
  "phase current stayed at 30.02 A, and battery power was 18.2 ± 0.4 W with the GaN stage at 40 kHz against " +
  "19.6 ± 0.4 W with silicon at 20 kHz, a 7.1 ± 0.1 % saving at both loads. Peak knee-extensor demand without the " +
  "exoskeleton fell to 28.4 N·m (nominal) and 26.8 N·m (low), and assistance reduced it by 23.6 ± 0.7 % and " +
  "20.0 ± 1.0 %, and reduced average demand by 41.6 ± 1.0 % and 56.8 ± 1.2 %. These offloads remain conditional on " +
  "the assumed knee share of the diver's power (S)."));
C.push(...figure(path.join(FIG, "fig07_water_load.png"),
  "Water-load sensitivity (E5, three seeds, mean ± 95 % CI). (a) Peak knee-extensor demand without the exoskeleton. " +
  "(b) Change in peak demand with assistance. (c) HX711 10 SPS force overshoot against the ideal sensor, paired by " +
  "seed. (d) Peak phase current. Evidence class: simulation."));

C.push(H2("F. Reduced-Order Laws (E6)"));
C.push(P("Equation (1) reproduced the closed loop as reported in Section IV-B. For the encoder, the open-loop noise model " +
  "under-predicted the closed loop by factors of 1.07–1.54 across 8–14 bits, so a single calibration factor of 1.34, " +
  "fitted on seeds 1–5 over 8, 10 and 12 bits, is used for prediction. E9 tested it out of sample on seeds 6–10. It " +
  "predicted the closed loop within −9.3 % to +4.6 % at 9–12 bits, including 9 and 11 bits, which were never used " +
  "for fitting (−4.5 % and +4.6 %), and within +24 % at 8 bits; the mean absolute error over 8–12 bits was 10 %. At 14 bits, " +
  "outside the fitting range, it over-predicted chatter by 45 %, so Eq. (3) is reliable for interpolation and " +
  "conservative in extrapolation, and E7 uses it for trends and orders of magnitude. The knee's assist pulse has a 10–90 % rise of 0.38 s (0.64 s full " +
  "rise) in a 2.347 s cycle, which places it where converter choice matters only below about 80 SPS (Fig. 4a; L)."));

C.push(H2("G. Other Exoskeleton Classes (E7)"));
C.push(P("Table I lists the class parameters. They come from the cited papers and datasheets where published and are " +
  "marked as estimates otherwise. Three results carry over (Fig. 8)."));
C.push(...table("Exoskeleton classes and the parameters used in E7",
  ["Class", "Torque sensing", "Assist pulse, 0–100 % rise", "Bus / gear", "Sources"],
  [["Underwater knee, cable (this model)", "Load cell", "0.64 s (simulated)", "48 V / 6:1", "[@wu]; Sim D"],
    ["Underwater hip, DiveMate class", "Motor current", "0.95 s (paper timing, cycle estimated)", "24 V / 9:1", "[@zhou]"],
    ["Land ankle, ExoBoot class", "Motor current", "0.35 s (paper timing, stride estimated)", "n.p. / belt", "[@shepherd, @leepan, @nagaraja]"],
    ["Land knee, QDD AK80-9 (squat)", "Motor current", "1.2 s (estimated)", "22.2 V / 9:1", "[@joshi, @scheidl]; [D22]"],
    ["Land hip, QDD M-BLUE", "Motor current", "n.p.", "n.p. / 9:1", "[@nesler]"],
    ["Soft exosuit, ankle and hip cables", "Load cell (converter n.p.)", "0.077–0.083 s (paper timing, stride estimated)", "48 V / n.p.", "[@bae, @lee18]"]],
  [2300, 1400, 2400, 1300, 1960],
  "n.p.: not published in the sources read. Estimates: kick cycle 1.59 s (DiveMate), stride 1.1 s, squat cycle 3 s."));
C.push(P("First, the converter result transfers only to classes that close a force loop on a load cell, and among those " +
  "its severity depends on pulse speed. The soft exosuit's force pulses rise in about 80 ms, so the HX711 at 80 SPS " +
  "under-reads them by 31–34 % and even the NAU7802 at 320 SPS by 1.7–1.8 %. At least 320 SPS with a sinc^{3} or " +
  "sinc^{4} filter is needed to keep the under-read below 2 %, against 40–80 SPS for the underwater knee and " +
  "20–40 SPS for the slow squat profile (L). The soft-exosuit papers do not publish their converter, so this is a " +
  "requirement, not a criticism of those devices."));
C.push(P("Second, the GaN advantage stays small. With each class's published bus voltage, gear ratio and speed constant " +
  "in the E1 loss model and a synthetic mission, the inverter saving of GaN at 40 kHz over silicon at 20 kHz was 0.41 W " +
  "for the DiveMate class and 0.45 W for the AK80-9 squat, at most 1.0 % and 2.4 % of the electrical overhead (battery " +
  "power minus mechanical output). A check on Simulation D's own parameters showed that the synthetic mission " +
  "reproduces the real inverter loss within 4–7 % and the saving exactly (0.58 W), but it misses the 30 A rewind " +
  "transient (18.5 A instead) and overstates mechanical power about six-fold. Synthetic profiles can therefore be used " +
  "for loss, but not for peak-current sizing or battery shares (L). The 100 V transistors are oversized for the " +
  "22–24 V classes, where 40–60 V parts would be the fair comparison; at a lower bus voltage the switching terms, and " +
  "with them the GaN advantage, shrink further."));
C.push(P("Third, with the calibrated Eq. (3) at Simulation D's loop bandwidth, the encoders in use leave chatter at " +
  "0.14–0.38 % of peak assist torque: 0.022 N·m for the 16-bit AK80-9 and 0.095 N·m for a 14-bit M-BLUE-class drive, " +
  "for which 13–14 bits suffice for a 1 % limit. Because the optimum gear ratio *G*^{*} is 0.9–1.2 for these rotors, all " +
  "practical reductions lie above it, and at a fixed loop bandwidth a higher gear ratio increases quantisation chatter " +
  "rather than reducing it (Fig. 8c; L, assuming Simulation D's bandwidth, which none of these classes publishes)."));
C.push(...figure(path.join(FIG, "fig08_other_classes.png"),
  "Other exoskeleton classes (E7). (a) Converter under-read at each class's assist pulse; filled markers denote classes " +
  "that use a load cell in the force loop. (b) Inverter loss, silicon at 20 kHz against GaN at 40 kHz, with the " +
  "synthetic-mission check on Simulation D. (c) Calibrated encoder chatter against gear ratio for Simulation D's rotor " +
  "at three resolutions, with class operating points at their own rotor inertia. Evidence class: law-derived."));

// ------------------------------------------------------------------ V. Discussion
C.push(H1("V. Discussion"));
C.push(P("Table II collects the claims, the position each one challenges and the evidence behind it. The common thread " +
  "is that a chip's figure of merit becomes a system property only through a specific mechanism in the loop, and the " +
  "mechanism, not the figure of merit, should drive selection. For the converter the mechanism is the once-per-cycle " +
  "sampling of an iterative force law, which turns latency into force error. For the inertial sensor it is the " +
  "fusion filter, which makes dynamic acceleration, not noise, the dominant error. For the power stage it is the small " +
  "share of inverter loss in the electrical budget. For the encoder it is the derivative gain, which turns " +
  "quantisation into torque only until quantisation falls below sensor noise."));
C.push(...table("Claims, the positions they challenge, and evidence",
  ["Claim of this paper", "Position challenged", "Evidence", "Class"],
  [["GaN reduces inverter loss 2.4–4.8× but battery power only about 4–7 % (0.4–0.6 W across classes)",
    "Wide-bandgap switches materially extend exoskeleton runtime", "E1, E5, E7; [D1]–[D4]; audit", "S, L, D"],
    ["The drive must be rated for a 30 A, 1 ms transient, about 76× the mean battery current",
      "Size the drive on continuous or average current", "E1, E5", "S"],
    ["Dry bench testing, not diving, is the thermal design case", "Underwater operation is the thermal challenge",
      "E1 (assumed convection)", "S"],
    ["Under a per-cycle force law, converter latency decides force accuracy; 10 SPS overshoots by +11 % to +72 %",
      "Rank converters by resolution and noise", "E2, E5, E6, E8; [D10]–[D13]", "S, L, D"],
    ["320 SPS or faster is needed only for force pulses of about 80 ms (soft exosuits)",
      "One converter specification fits all exosuits", "E7; [@bae, @lee18]", "L, P"],
    ["For a slow-event trigger, five IMUs give the same angle error; filter τ and mounting dominate",
      "Higher-grade IMUs improve phase detection", "E3, E5; [D14]–[D18]", "S, D"],
    ["Encoder resolution saturates at 12 bits; noise and latency matter above it", "More counts per turn is better",
      "E4, E5, E6, E8; [D19]–[D21]", "S, L, D"],
    ["At fixed bandwidth, a higher gear ratio raises quantisation chatter",
      "Reduction always improves effective resolution", "E7, Eq. (3)", "L"],
    ["Electronic conclusions do not change with the uncertain water load",
      "Hydrodynamic uncertainty invalidates the simulation", "E5 (six load cases)", "S"],
    ["Current practice already avoids the HX711 and GaN in exoskeletons", "None (consistency check)",
      "Drive and device survey", "P, M"]],
  [3000, 2700, 2460, 1200]));
C.push(P("The results also explain the practice surveyed in Section II. Silicon drives remain the norm because, at " +
  "exoskeleton currents and switching frequencies, the energy argument for GaN is weak. The stronger argument for GaN " +
  "in this application is one the simulation does not price: the smaller filter components and higher current-loop " +
  "bandwidth that a higher switching frequency allows. Likewise, the research community's avoidance of slow bridge " +
  "converters, and its reliance on motor-current torque estimates where a load cell is not essential, are consistent " +
  "with the latency mechanism identified here. Where a design does need a load cell in a fast force loop, as in soft " +
  "exosuits, the converter must be specified by delay first and resolution second."));
C.push(P("The underwater setting changes fewer electronic requirements than expected. Water is an effective heat sink " +
  "for a sealed capsule, and the uncertain hydrodynamic load changed the biomechanical benefit (an 18–26 % reduction " +
  "in peak demand across the load band) but none of the electronic conclusions. The underwater-specific requirements " +
  "found lie in the sensing hardware. The LSB210 load cell modelled here is rated for fresh water to about 15 m for " +
  "less than a week [D8], whereas the device of [@wu] is described as operating to about 50 m, and its zero drift below " +
  "the cell's compensated temperature range is known only by extrapolation."));

// ------------------------------------------------------------------ VI. Limitations
C.push(H1("VI. Limitations"));
C.push(P("All results labelled S and L are simulation predictions. The platform is validated against [@wu] in scalar " +
  "design targets only (moment arm, peak assist torque and its timing, trigger phase), not in measured force or " +
  "torque waveforms. The model prescribes knee kinematics, so assistance " +
  "cannot change the kick itself. Its default ellipsoid fluid load is about twice the largest load a published power " +
  "balance allows; E9 calibrates the drag to that balance, but the knee's share of the diver's mechanical output is " +
  "assumed, not measured, so the biomechanical offloads are reported as a band. The converter result is specific to the once-per-cycle iterative force law; a " +
  "continuous force loop is treated only analytically, by Eq. (2). The HX711 filter order, the silicon reverse-recovery charge at low current, the GaN " +
  "dead time (15 ns from reference designs, whereas one open GaN drive uses 100 ns), the capsule convection " +
  "coefficients and the motor's inductance and pole count are not available from datasheets; where their effect was " +
  "audited it is reported as a range. E4 models resolution only; encoder noise and read delay, and the " +
  "HX711 filter order, are covered by single-seed reruns (E8). Seeds vary only the kick sequence and sensor noise, so " +
  "the confidence intervals do not include parameter uncertainty; the uncertain parameters were varied one at a time " +
  "(Q_{rr} range, filter order, water load, E8), not in a joint sensitivity analysis. The calibration factor of Eq. (3) " +
  "was tested out of sample only within one device and loop bandwidth. The inertial-sensor model is planar, uses assumed bias-instability values for the four " +
  "consumer parts and tests only a slow-event trigger. The analysis " +
  "of other classes uses estimated cycle times, assumed joint speeds and Simulation D's position-loop bandwidth, and " +
  "two of the five classes publish no motor constants. Seeds were limited to five (ten for the calibrated loads of " +
  "E9), and three for the E5 water band. " +
  "Finally, the platform reproduces the published parameters of [@wu]; details available only in its full text could " +
  "not be verified and are not used."));

// ------------------------------------------------------------------ VII. Conclusion
C.push(H1("VII. Conclusion"));
C.push(P("Placed inside a closed-loop exoskeleton model, datasheet figures of merit mispredicted system performance for " +
  "all four chip families examined. The decisive specifications were converter latency relative to the assist pulse, " +
  "peak transient current rather than average current, fusion-filter and mounting design rather than sensor grade, " +
  "and encoder noise and latency rather than resolution beyond 12 bits; GaN switching gave a consistent but modest " +
  "system gain. Reduced-order laws checked against the closed loop allow these findings to be applied to other " +
  "exosuits without a full model of each, and they identify cable-driven soft exosuits as the class where converter " +
  "selection is most critical. The next step is a bench test of the two predictions most open to falsification: the " +
  "force overshoot of a slow bridge converter under the iterative force law, and the energy cost of encoder read " +
  "latency."));

// ------------------------------------------------------------------ Appendices (before references are printed so their citations are numbered)
const APP = [];
APP.push(H1("Appendix A. Datasheets and Databases Used"));
APP.push(P("Each chip parameter used by E1–E4 was checked against the primary document listed below (audit of 4 Dec. " +
  "2026; 89 parameter rows). Of the 73 parameters taken directly from chip datasheets, 59 match and 5 do not: the " +
  "EPC2302 gate-source charge (8.9 nC against 7.0 nC used), its on-resistance temperature coefficient, the GaN " +
  "thermal path (top-side instead of board-side resistance) and a slightly low BSC035N10NS5 temperature coefficient. " +
  "None changes a conclusion. Thirteen rows rest on assumptions, which are stated in Section VI.", { noIndent: true }));
APP.push(...table("Datasheets and reference documents",
  ["ID", "Document (revision)", "Technology", "Used in"],
  [["D1", "Infineon BSC035N10NS5 datasheet (Rev 2.5, 2022)", "Si trench MOSFET, 100 V", "E1"],
    ["D2", "TI CSD19531Q5A datasheet (SLPS406B, 2014)", "Si MOSFET, 100 V", "E1"],
    ["D3", "EPC2218 datasheet (rev. 2026-02-20)", "GaN e-mode HEMT, 100 V", "E1"],
    ["D4", "EPC2302 datasheet (rev. 2026-04-29)", "GaN e-mode HEMT, 100 V, PQFN", "E1"],
    ["D5", "TI DRV8353 datasheet (SLVSDY6A)", "100 V gate driver (Si dead time)", "E1"],
    ["D6, D7", "TI TIDA-010936 and TIDA-00909 design guides", "GaN inverter reference designs", "E1"],
    ["D8, D9", "FUTEK LSB210 drawing FI1318-D; item FSH03943", "Submersible S-beam load cell", "E2"],
    ["D10", "Avia HX711 datasheet", "24-bit ΔΣ bridge ADC", "E2"],
    ["D11", "Nuvoton NAU7802 datasheet (Rev 1.7)", "24-bit ΔΣ bridge ADC", "E2"],
    ["D12", "TI ADS1220 datasheet (SBAS501D)", "24-bit ΔΣ ADC", "E2"],
    ["D13", "TI ADS131M04 datasheet (SBAS890D)", "4-channel 24-bit ΔΣ ADC", "E2"],
    ["D14", "Movella Xsens MTi-3 leaflet (2025)", "MEMS AHRS module", "E3"],
    ["D15", "TDK ICM-42688-P datasheet (Rev 1.2; current v1.9)", "6-axis MEMS IMU", "E3"],
    ["D16", "ST LSM6DSV16X datasheet (DS13510 Rev 4)", "6-axis MEMS IMU", "E3"],
    ["D17", "Bosch BMI270 datasheet (rev 1.6, 2026)", "6-axis MEMS IMU", "E3"],
    ["D18", "InvenSense MPU-6000/6050 specification (Rev 3.4)", "6-axis MEMS IMU (legacy)", "E3"],
    ["D19", "ams OSRAM AS5047P datasheet (v2-00)", "14-bit magnetic encoder", "E4, audit"],
    ["D20", "ams OSRAM AS5600 datasheet (v1-06)", "12-bit magnetic sensor", "E4, audit"],
    ["D21", "MPS MA730 datasheet (Rev 1.1)", "14-bit magnetic sensor", "E4"],
    ["D22", "CubeMars AK80-9 V3.0 KV100 product page", "QDD actuator with driver and encoder", "E7"]],
  [800, 4300, 2900, 1360],
  "Full URLs, revisions and per-parameter status are in the datasheet audit of the supplementary repository (Data " +
  "and Code Availability). Databases used: Crossref and Semantic Scholar (bibliographic verification), the U.S. FDA " +
  "510(k) database [@fda], Google Patents, the GitHub API (licences) and the device-class survey (supplementary " +
  "repository)."));
APP.push(P("Literature and market sources were validated separately: of 86 claims, 56 were verified, 20 partly " +
  "verified, 7 unverifiable and 3 contradicted. Claims that failed validation are excluded from this paper, among " +
  "them a metabolic reading of an EMG meta-analysis [@li], an unverifiable diver-drag law, a single-source " +
  "diver-propulsion market figure and an unverified kick-speed figure.", { noIndent: true }));

APP.push(H1("Appendix B. Evidence Classes"));
APP.push(...table("Evidence classes",
  ["Class", "Meaning", "Strength and limit"],
  [["S", "Closed-loop MuJoCo simulation (Simulation D), this work", "Mechanism-level; needs hardware confirmation"],
    ["L", "Reduced-order law checked against S", "Transfers S to other devices; inherits the limits of S and the class estimates"],
    ["D", "Manufacturer datasheet or reference design", "Component behaviour at the stated test conditions only"],
    ["P", "Peer-reviewed paper or preprint", "Device-level facts; preprints are not peer reviewed"],
    ["M", "Market report, press or manufacturer release", "Context only; never used to prove a technical claim"]],
  [800, 4200, 4360]));

APP.push(H1("Appendix C. Simulation Evidence"));
APP.push(P("The plate below shows the E2 mechanism in the model itself. It comes from full 120 s runs with seed 1 at " +
  "the same steady-state kick (right leg, kick 44), so the four frames are paired. Single-kick values exceed the " +
  "20-kick means by 5–11 % because the means use phase-binned peaks. Renders of the other cases are in the " +
  "repository (Data and Code Availability).", { noIndent: true }));
const plates = [
  ["e2_compare_4adc_same_instant.png", "E2: the four converter cases at the same instant (the true peak of the HX711 10 SPS case), reading against true force."],
];
for (const [f, cap] of plates) APP.push(...figure(path.join(REN, f), cap + " Evidence class: simulation.", 6.0));

// ------------------------------------------------------------------ back matter (IEEE order: appendices, availability, acknowledgment, references)
APP.push(H1("Data and Code Availability"));
APP.push(P("The simulation model, the experiment scripts (E1–E9), the raw results, the figure and render scripts, " +
  "the renders and the datasheet and source audits are available at " +
  "https://github.com/SenCruCiAl/underwater-knee-exoskeleton. A Zenodo DOI will be minted for the version cited " +
  "at submission.", { noIndent: true }));
APP.push(H1("Acknowledgment"));
APP.push(P("[Funding and acknowledgments.]", { noIndent: true }));

// References: numbered by first citation in body + appendices
const REFBLOCK = [H1("References")];
order.forEach((k, i) => REFBLOCK.push(new Paragraph({ spacing: { after: 40 }, indent: { left: 480, hanging: 480 },
  tabStops: [{ type: TabStopType.LEFT, position: 480 }],
  children: [new TextRun({ text: `[${i + 1}]\t`, size: 16 }), ...runs(REFS[k], { size: 16 })] })));
const unused = Object.keys(REFS).filter(k => !order.includes(k));
if (unused.length) console.warn("uncited references (omitted):", unused.join(", "));

// ------------------------------------------------------------------ document
const doc = new Document({
  creator: "[Author]",
  title: "Semiconductor specifications and exoskeleton performance",
  styles: {
    default: { document: { run: { font: FONT, size: 20 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 20, smallCaps: true },
        paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 20, italics: true },
        paragraph: { spacing: { before: 160, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  sections: sectionize(C.slice(0, FRONT_N), [...C.slice(FRONT_N), ...APP, ...REFBLOCK]),
});

// Title block full width, body in two columns; each wide figure/table gets its own continuous one-column section.
function sectionize(front, body) {
  const page = { size: { width: 12240, height: 15840 }, margin: MARGIN };
  const secs = [{ properties: { page }, children: front,
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], size: 16 })] })] }) } }];
  let run = [];
  const flush = (children, cols) => children.length && secs.push({ children,
    properties: { page, type: SectionType.CONTINUOUS, column: { count: cols, space: COL_GAP } } });
  for (const b of body) {
    if (b && b.wide) { flush(run, 2); run = []; flush(b.wide, 1); } else run.push(b);
  }
  flush(run, 2);
  return secs;
}
Packer.toBuffer(doc).then(buf => {
  const out = path.join(__dirname, "..", "manuscript.docx");
  fs.writeFileSync(out, buf);
  console.log("wrote", out, buf.length, "bytes;", figNo, "figures,", tabNo, "tables,", order.length, "references");
});
