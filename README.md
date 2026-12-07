# Skin Cancer Referral at New Sites Without Local Labels

Code for the paper:

> **Skin cancer referral at new sites without local labels: workload floors, few-label calibration and shift monitoring across three external cohorts**
> Arshad Saeed, Saira Afzal, Tahira Afzal, Mubashir Hussain (submitted, 2026)

**Corresponding author:** Arshad Saeed, School of Information Sciences and Engineering, Bay Atlantic University, Washington, DC, USA (asaeed@stu.bau.edu)

---

## Main result

At α = 5%, a threshold calibrated on HAM10000 missed **17.3%** of malignant lesions on average at the three external cohorts and broke its promise in **96%** of model–seed–site runs (78–100% per model; 6 models × 3 seeds × 3 sites). Weighted conformal recalibration, using no labels from the new site, lowered the **average** miss rate to **4.6%**, but this varied by site (PAD-UFES-20 1.5%, BCN20000 4.6%, MILK10k 7.6%) and came with a referral rate of 93%. Melanoma-specific misses under WCP stayed above 5% (5.2–13.4%). Quantile transfer made misses worse (26–28%).

Decisions are made **per image**; confidence intervals resample whole lesions. A lesion-level sensitivity analysis (a lesion is referred if any of its images is referred) is in `notebooks/skin_referral_lesion_level_kaggle.ipynb`.


## What each analysis answers

| Question | Where in the paper | Notebook |
|---|---|---|
| Does a source-tuned referral threshold keep its 5% miss target at new sites? | Sections 4.3-4.5, Tables 4-5 | `skin_referral_analysis_v2_kaggle.ipynb` |
| Does image-level splitting of HAM10000 leak? (seeds 42-44) | Section 4.1, Table 2, Table S20 | `skin_referral_leakage_seeds_kaggle.ipynb` |
| Does WCP still work when fitted on an earlier unlabelled batch (deployment-faithful)? | Section 4.7, Table 6 | `skin_referral_revision_kaggle.ipynb` |
| Lesion-disjoint ORACLE, weight diagnostics, refusal baselines, class-specific misses | Sections 4.7-4.8, Tables 7, S7-S12 | `skin_referral_revision_kaggle.ipynb`, `skin_referral_revision_extra_kaggle.ipynb`, `skin_referral_revision_extra2_kaggle.ipynb` |
| How much referral is unavoidable (oracle workload floor) and what does fixed capacity cost? | Section 4.9, Table 8, Fig. 6A | `skin_referral_extensions_kaggle.ipynb` (Z1) |
| Does a stronger model (fine-tuned DINOv2) lower the workload floor? | Section 4.9, Table S21 | `skin_referral_strong_model_kaggle.ipynb`; results in `results/strong_model.md` |
| How many local labels are needed (few-label rule)? | Section 4.10, Table 9, Fig. 6B | `skin_referral_extensions_kaggle.ipynb` (Z2) |
| Melanoma-specific threshold | Section 4.11, Table S16 | `skin_referral_extensions_kaggle.ipynb` (Z3) |
| Per-image shift signals and leave-one-site-out gates | Section 4.12, Table S17 | `skin_referral_extensions_kaggle.ipynb` (Z4) |
| Sequential (CUSUM) monitoring of a deployment stream | Section 4.13, Table S18 | `skin_referral_monitoring_kaggle.ipynb` |

All numbers are also listed in `results/revision_analyses.md`.

## What this repository does

A skin cancer classifier is trained on HAM10000 and used as a **referral tool**: it auto-clears low-risk lesions and refers the rest to a dermatologist, with the promise that no more than α (for example 5%) of malignant lesions are auto-cleared.

We test whether that promise still holds when the same model is deployed at **new sites** (BCN20000, MILK10k with anatomical-site subgroups, PAD-UFES-20 smartphone images). We then compare **label-free recalibration methods** that use only unlabeled images from the new site:

| Method | Uses target labels? | Idea |
| --- | --- | --- |
| `SRC` | No | Split-conformal threshold from the source site only (baseline) |
| `WCP` | No | Weighted conformal prediction with a density ratio from a domain classifier; refers the case when the evidence is too weak ("certify or refuse") |
| `QTC` | No | Keeps the source auto-clear fraction on the target site |
| `QTC_LS` | No | QTC with EM label-shift (prevalence) correction |
| `ORACLE_n` | Yes, n = 20 or 50 malignant cases | Few-label reference |

The study also includes a **leakage audit** (image-level vs lesion-level splits of HAM10000).

## Repository layout

```
src/
  data_prep.py          Step 1: download, resize (512 px), label harmonization, lesion-level splits, overlap removal
  train.py              Step 2: 5 CNNs x 3 seeds + leakage-audit runs + frozen DINOv2 probe
  referral_lib.py       Referral rule and recalibration methods (SRC, WCP, QTC, QTC_LS, ORACLE)
  analysis.py           Step 3: discrimination, leakage audit, referral experiment tables
  figures.py            Step 4: figures, bootstrap CIs, skin-tone and artifact audits
  fig1_study_design.py  Figure 1
notebooks/
  skin_referral_kaggle.ipynb   Full pipeline in one notebook (Kaggle, GPU T4, Internet ON)
  skin_referral_revision_kaggle.ipynb        Revision analyses (CPU): deployment-faithful split, disjoint ORACLE,
                                             weight diagnostics, sensitivity, EM diagnostics, refusal baselines,
                                             hierarchical bootstrap, class-specific misses, cohort flow
  skin_referral_leakage_seeds_kaggle.ipynb   Leakage audit repeated for seeds 43 and 44 (GPU)
  skin_referral_revision_extra_kaggle.ipynb  Actinic-keratosis CIs, mixed models, environment and release files
  skin_referral_revision_extra2_kaggle.ipynb Domain-classifier specification/calibration sensitivity; excluded-image list
  skin_referral_extensions_kaggle.ipynb      Workload floor, fixed capacity, few-label rule, melanoma threshold, shift signals (LOSO)
  skin_referral_monitoring_kaggle.ipynb      Sequential CUSUM monitoring of deployment streams
splits/                 SHA-256 checksums of the lesion-level split manifests (files in the release dataset below)
figures/                Output figures
results/                Summary tables, incl. results/revision_analyses.md
```

## Release files

Analysis manifests, per-image scores, WCP weights, thresholds and decisions for every model and seed, the
adaptation/evaluation split membership, SHA-256 checksums and the environment file are in the Kaggle dataset
https://www.kaggle.com/datasets/arshadsaeed16/skin-referral-recalibration-release-files (no images).
Every excluded record with its exclusion reason: https://www.kaggle.com/datasets/arshadsaeed16/skin-referral-recalibration-excluded-images

## Data

All datasets are public. The code downloads them automatically.

| Dataset | Source | Licence |
| --- | --- | --- |
| HAM10000 | ISIC Archive, collection 212 | CC BY-NC 4.0 |
| BCN20000 | ISIC Archive, collection 249 | CC BY-NC 4.0 |
| MILK10k | ISIC Archive, collection 425 (doi:10.34970/648456) | CC BY-NC 4.0 |
| PAD-UFES-20 | Mendeley Data (doi:10.17632/zr7vgbcyr2.1) | CC BY 4.0 |

Please cite the original dataset papers when you use them. Licences listed here are as stated by the providers at download time; check the source pages before reuse.

## How to run

**Option A, Kaggle (recommended):** upload `notebooks/skin_referral_kaggle.ipynb`, set *Accelerator = GPU T4* and *Internet = ON*, then *Save & Run All*. The full run takes about 3 to 4 hours.

**Option B, local or Colab:**

```bash
pip install -r requirements.txt
export PROJ=./outputs/SkinCancer_Referral_Q1_2026
export LOCAL=./data_512
python src/data_prep.py     # ~40 min, needs internet
python src/train.py         # needs a CUDA GPU
python src/analysis.py
python src/figures.py
```

## Reproducibility

- Lesion-level 70/15/15 splits (5 split seeds generated, 42–46; seeds 42–44 used for training), stratified by class, grouped by `lesion_id`. A check asserts that no lesion appears in two subsets.
- External images are removed if they share an image ID or lesion ID with HAM10000, or are near-duplicates (perceptual hash, Hamming distance ≤ 4).
- Fixed seeds: 42, 43, 44 for training; split seeds 42–46.

## Citation

See `CITATION.cff`. The citation will be updated when the paper is published.

## License

Code: MIT License, © 2026 Arshad Saeed, Bay Atlantic University. Datasets keep their original licences.

## Notebooks (Kaggle)

| Notebook | What it does |
| --- | --- |
| `notebooks/skin_referral_kaggle.ipynb` | Full pipeline: data download and cleaning, training of all models, predictions (GPU) |
| `notebooks/skin_referral_effnet_fp32_kaggle.ipynb` | Re-runs EfficientNet-B3 with full-precision inference (fp16 overflowed for some images) |
| `notebooks/skin_referral_analysis_v2_kaggle.ipynb` | CPU analysis: discrimination, leakage audit, referral safety, paired tests, figures, audits |
| `notebooks/skin_referral_lesion_level_kaggle.ipynb` | Lesion-level sensitivity analysis and SHA-256 checksums of the split manifests |

`src/make_results.py` turns the result CSVs into manuscript-ready tables; `src/fig_results.py`, `src/fig_extra.py` and `src/fig1_study_design.py` draw the figures.
