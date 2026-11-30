# PSR Audit Engine

**What this is.** Code, figures and data for the paper *Prediction Survival Rate as a Transferable Audit Procedure for Theoretical Commitments: Four Demonstrations and the Boundaries of Value* (Yuqing Zhang, independent researcher, 2026) — a reportable audit procedure for how much of a formal theory's prediction actually survives once its parameters are constrained by published effect sizes that are independent of the model.

**Reproduce (20 seconds).** `pip install numpy matplotlib` once, then:

```bash
python3 02_code/psr_calib.py
```

It re-runs the criterion-layer calibration behind Table 6 (400,000 simulations, seed 20261130). Correct output at interval half-width se = 0.200 — `d*=0.00 → 0.0% survives / 32.2% overturned`; `d*=0.30 → 2.5% / 2.5%`; `d*=0.45 → 11.2% / 0.3%`; `d*=0.62 → 36.0% / 0.0%` (remainder undecidable). If these match, the engine is running as published.

**Cite.**

> Zhang, Y. (2026). *Prediction Survival Rate as a Transferable Audit Procedure for Theoretical Commitments: Four Demonstrations and the Boundaries of Value* [Preprint]. OSF Preprints. DOI pending. ORCID 0009-0005-0488-2965.

---

## The four results

| Demonstration | PSR_dir | PSR_mag | What happened |
|---|---|---|---|
| Own framework (the procedure auditing itself) | 2/3 | 1/3 | One direction overturned; magnitudes shrink |
| Implementation intentions | 2/3 | 2/3 | Two predictions survive, one crosses zero |
| Cumulative prospect theory | 3/4 | 3/4 | Three magnitudes shrink 22–56%; the fourth crosses zero and is undecidable |
| Ego depletion | 1/4 | 1/4 | d = 0.62 collapses to 0.04–0.06; three independent anchors overturn the magnitude |

`PSR_dir` = predictions whose direction holds and is decidable inside Θ_emp, over predictions that hold inside Θ_demo. `PSR_mag` = the same denominator, counting only predictions whose empirical median stays within an order of magnitude of the demonstration value. Both are ratios, not scores, and they are comparable only when three disciplines hold: independent anchors, demonstration region fixed first, thresholds fixed first.

---

## Quick check in detail

```bash
python3 02_code/psr_calib.py          # 400k runs, seconds
```

Expected output for the whole calibration block (Table 6; each cell is survival / overturning, the remainder being undecidable):

| true effect d* | se = 0.200 | se = 0.100 | se = 0.071 | se = 0.045 |
|---|---|---|---|---|
| 0.00 | 0.0% / 32.2% | 0.0% / 85.1% | 0.0% / 98.9% | 0.0% / 100.0% |
| 0.30 (at the threshold) | 2.5% / 2.5% | 2.5% / 2.5% | 2.5% / 2.5% | 2.5% / 2.5% |
| 0.45 | 11.2% / 0.3% | 32.2% / 0.0% | 56.3% / 0.0% | 91.8% / 0.0% |
| 0.62 (the ego-depletion commitment) | 36.0% / 0.0% | 89.2% / 0.0% | 99.5% / 0.0% | 100.0% / 0.0% |

---

## Full rerun

```bash
python3 02_code/psr_abc.py            # seven-cut rejection ABC, N = 4,000,000, seed 20261130
```

The expensive step: expect **tens of minutes and a few GB of RAM** on a laptop. It is deterministic given the seed, so any machine should return the same acceptance rates. Check them against Appendix A.6:

| cut | acceptance rate |
|---|---|
| V1 baseline (4 factors uniform on [0,1], constraints A1, A3, A4) | 4.53% |
| V2 + A1 only | 4.53% |
| V3 λ ~ U[0,1] + A1 only | 1.85% |
| V4 + bw in [0.05, 0.20], loose in [0.24, 1] | 0.19% |
| V5 + dist in [0.4, 0.6] | 0.013% |
| V6 + A5 (corrected OR 1.31) | 3.39% |
| V7 + A5 + A6 | 2.33% |

`build_psr_en.py` rebuilds the manuscript `.docx` and needs `python-docx`; the PDF is produced separately (e.g. `soffice --headless --convert-to pdf`). The `.docx` expects Times New Roman, Arial and SimSun/SimHei — without them the layout shifts, not the content.

---

## What is *not* recomputable from this code

Stated here so nobody discovers it the hard way:

- **Figures 1, 2 and 4** are the author's original renderings, kept as bitmaps because they predate this repository. Figure 1 was relabelled ("Demonstration domain" → "Demonstration region", "Empirical domain" → "Empirical region") so its words match the running text; Figures 2 and 4 are unchanged. No script here regenerates them.
- **Figures 3, 5 and 6** are generated: `make_fig3_en.py`, `make_fig5_en.py`, `make_fig6.py`.
- `make_figs.py` builds a **Chinese-labelled** set of all six figures (the Chinese edition's artwork); it is not the source of the English files in `03_figures/`.

Per-figure provenance: [`03_figures/PROVENANCE.md`](03_figures/PROVENANCE.md).

---

## Layout

```
├── README.md
├── LICENSE                 CC BY 4.0 (text, figures, data); code under MIT on request
├── requirements.txt
├── CITATION.cff
├── 02_code/
│   ├── psr_abc.py          seven-cut rejection ABC (V1–V7, N = 4M, seed 20261130)
│   ├── psr_calib.py        criterion-layer calibration (400k runs)
│   ├── build_psr_en.py     rebuilds the English manuscript
│   ├── make_fig3_en.py     Figure 3 (four CPT predictions)
│   ├── make_fig5_en.py     Figure 5 (ego depletion vs hard anchors)
│   ├── make_fig6.py        Figure 6 (anchor-replacement experiment)
│   └── make_figs.py        Chinese-labelled figure set
├── 03_figures/             six figures, numbered as in the paper, + PROVENANCE.md
│   ├── fig1_flow.png
│   ├── fig2_intention.png
│   ├── fig3_cpt.png
│   ├── fig4_weighting.png
│   ├── fig5_egodepletion.png
│   └── fig6_anchor_swap.png
└── 04_data/
    └── anchors.csv         anchor independence scores (Table A2, as data)
```

---

## Terminology

Text and figures use the same words, deliberately: Θ_demo and Θ_emp are the **demonstration region** and the **empirical region**; the value at Θ_demo is the **demonstration value** (called *signature value* where the theory's own published number is meant); ego-depletion verdicts are **survives** and **overturned**, and *overturned* always means the magnitude commitment fails — never that the theory as a whole has been refuted.

## Scope and non-claims

PSR audits how fragile a theory is in the face of data. It is **not** a causal test and says nothing about whether an intervention works; it does not license claims that a theory has been verified or falsified, nor any correlation of the form "the more established the model, the higher the PSR". The calibration in Section 7.6 covers the criterion layer only; a full-pipeline calibration (model misspecification, non-identifiability) has not been done.

---

## Licence

Text, figures and data: **CC BY 4.0** — see [`LICENSE`](LICENSE). Code: **MIT on request**, no conditions; open an issue and it will be relicensed.

## Reporting a number that does not reproduce

Open an issue with (1) the number you expected, (2) the number you got, (3) your Python/NumPy versions and the command you ran. This repository's whole claim is that its numbers are recomputable, so a mismatch is a bug in the paper, not in your setup — and will be treated as one.

Contact: kingmysiro@163.com · ORCID 0009-0005-0488-2965

> （注：部分内容由豆包 AI 生成）