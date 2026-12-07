# Stronger model: fine-tuned DINOv2 ViT-B/14 (paper Section 4.9, Supplementary Table S21)

Question: does better discrimination lower the oracle workload floor r* at a new site?

- Notebook: `skin_referral_strong_model_kaggle.ipynb` (Kaggle, GPU T4 x2). Same lesion-level splits and seeds (42-44) as the main run; DINOv2 ViT-B/14 (`vit_base_patch14_dinov2.lvd142m`) fine-tuned end to end, backbone lr 2e-5, head lr 1e-3, weight decay 0.05, 20 epochs, batch 64, one-cycle schedule, grad clip 1.0. PAD-UFES-20 taken from the Kaggle dataset `mahdavi1202/skin-cancer`.
- `strong_model_summary.csv`: mean over 3 seeds x 3 external sites, all seven models, alpha = 0.05.
- `strong_model_by_site.csv`: the same by external site.

Columns: in_bal_acc / in_auc = HAM10000 internal test; ext_auc = malignant AUROC at the external site; src_* / wcp_* = source threshold / weighted conformal recalibration (miss, referral, share of runs above 5%, melanoma miss); r_star = oracle workload floor; cap80 / cap90 = malignant miss at a fixed referral capacity of 80% / 90%; few20_* = stricter of WCP and a 20-label threshold (mean miss / share of draws above 5%).

Result: fine-tuned DINOv2 had the highest external AUROC (0.788) and the lowest floor (0.913; 0.926 / 0.914 / 0.899 at BCN20000 / MILK10k / PAD-UFES-20). Across 63 run-site pairs, Spearman rho(ext_auc, r_star) = -0.70 (p = 1.4e-10), Pearson -0.74, slope -1.9 points of referral per +0.10 AUROC. Better discrimination lowers the floor, but only marginally. WCP values of the six main models differ slightly from the main tables because the domain classifier was refitted with new cross-fitting folds.
