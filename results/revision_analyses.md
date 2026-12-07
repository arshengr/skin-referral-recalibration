# Revision analyses (Kaggle: SkinCancer Referral Q1 - revision analyses, v1)
## R1 inductive (adapt on 50% lesions, evaluate on disjoint 50%; 3 splits), pooled, alpha .05
method,size,mal_miss,mel_miss,referral,break
SRC,-,0.173,0.199,0.784,0.963
WCP_transductive(on eval half),-,0.045,0.086,0.927,0.358
WCP_inductive,100,0.072,0.118,0.894,0.537
WCP_inductive,250,0.055,0.101,0.915,0.475
WCP_inductive,500,0.050,0.091,0.923,0.395
WCP_inductive,1000,0.044,0.088,0.930,0.340
WCP_inductive,all,0.044,0.084,0.929,0.346
QTC_inductive,all,0.273,0.320,0.668,0.944
QTC_LS_inductive,all,0.258,0.294,0.688,0.932
## R2 ORACLE disjoint (50 draws), pooled
alpha,n,miss,p2.5,p97.5,referral,breaks
0.05,20,0.048,0.0,0.173,0.938,0.361
0.05,50,0.039,0.0,0.112,0.949,0.289
0.10,20,0.094,0.001,0.263,0.878,0.388
0.10,50,0.098,0.023,0.202,0.873,0.431
by site a.05 n50: bcn .040 (0-.112) ref .947 br .309; milk .039 (0-.110) .946 .283; pad .039 (0-.114) .953 .276
by site a.05 n20: bcn .052 (0-.175) .929 .413; milk .046 (0-.170) .939 .342; pad .045 (0-.164) .945 .327
## R3 weight diagnostics (mean over 18 runs; BCN / MILK / PAD)
domain_auc .940/.923/.961 (min .585/.569/.594); brier .034/.088/.045; ECE .010/.014/.019
n_src_mal 357 (343-372); ESS_src_mal 34.2/38.2/11.0 (min 6.4/28.2/2.6; max 326/55/30)
w_src_mal p50 .167/.343/.094; p90 1.18/5.52/0.35; p99 31.4/48.0/23.9; max 46.5/50/36.4
frac src mal clipped .011/.018/.008; frac target clipped .503/.286/.745
refused by own weight a.05: .543/.200/.809 ; a.10: .352/.000/.685
main rerun check: a.05 SRC .172/.139/.207, WCP .046/.077/.015, WCP ref .909/.890/.978 (matches paper)
## R4 sensitivity (alpha .05, pooled over 54 runs): miss / mel / referral / break
default clip50 pca64 C0.1: .046/.081/.926/.37
C=0.01 .050/.087/.918/.389 ; C=1 .045/.082/.927/.37
clip 10 .066/.083/.907/.407 ; clip 20 .052/.077/.922/.37 ; clip 100 .053/.095/.915/.426 ; no clip .089/.153/.873/.593
pca 16 .065/.097/.902/.556 ; pca 32 .063/.100/.902/.50 ; pca 128 .038/.070/.940/.259
## R5 EM (mean (min-max) over 18 runs) BCN / MILK / PAD
true mal prev .571/.814/.796 ; source .198 ; mean predicted .291(.183-.486)/.413(.268-.631)/.298(.180-.448)
EM estimate .168(.001-.744)/.344(.024-.802)/.152(.000-.501) ; same with uniform init ; iterations 67(32-123)/51(20-142)/48(26-114); all converged
## R6 baselines (source-tuned familiarity gate + SRC), alpha .05 pooled: miss/mel/ref/break
entropy q.95 .169/.190/.787/.963 ; q.8 .154/.174/.805/.963 ; q.5 .118/.126/.854/.926
maxprob q.95 .169/.190/.787/.963 ; q.8 .153/.170/.807/.963 ; q.5 .116/.124/.856/.944
kNN q.95 .143/.153/.820/.944 ; q.8 .099/.094/.878/.833 ; q.5 .046/.041/.944/.333
kNN q.5 by site: BCN .032/.956/.278 ; MILK .054/.934/.333 ; PAD .051/.942/.389
alpha .10: kNN q.5 .065/.061/.921/.204 ; entropy q.5 .155 ; maxprob q.5 .154
## R7 paired SRC vs WCP (54 runs)
a.05: both break 20, only SRC 32, only WCP 0, neither 2 ; dmiss .127 (hier. bootstrap 95% CI .055-.205) ; dref .142 (.047-.242)
a.10: both 22, only SRC 32, only WCP 0, neither 0 ; dmiss .161 (.024-.296) ; dref .184 (.025-.335)
mixed model failed (statsmodels shape error) -> not reported
## R8 class-specific miss, alpha .05 (SRC -> WCP), n malignant images
BCN: AKIEC(AK) 1088 .265->.061 ; BCC 3670 .158->.034 ; MEL 4626 .157->.052 ; SCC 558 .208->.049
MILK: AKIEC(AK+SCC in situ) 292 .185->.119 ; BCC 2408 .120->.058 ; MAL_OTH(keratoacanthoma etc) 171 .238->.144 ; MEL 197 .143->.136 ; SCC 310 .191->.106
PAD: AKIEC(ACK) 730 .296->.016 ; BCC 844 .136->.011 ; MEL 52 .277->.054 ; SCC 192 .160->.014
## R9 provenance
raw listed -> final images (lesions): HAM coll212 11720 -> 11719 (8837); BCN coll249 18946 -> 17411 (4979); MILK coll425 10480 listed (5240 dermoscopic) -> 4149; PAD 2298 -> 2283 (1634)
confirm types HAM: histopath 6227, serial imaging 4238, single image expert consensus 1176, confocal 78
BCN: histopath 13117, missing 3168, confocal 1126 ; MILK: histopath 4047, single contributor clinical 102
histopath share by class: HAM AKIEC/BCC/MEL 1.0, BKL .673, DF .444, NV .371, VASC .461 ; BCN AKIEC .721 BCC .722 BKL .678 DF .804 MEL .945 NV .642 VASC .833 (missing confirm field counted as not histopath)
MILK AKIEC .958 BCC .999 BKL .952 DF .90 MAL_OTH 1.0 MEL .99 NV .838 VASC .897 ; PAD (biopsed) AKIEC .401 BCC 1.0 BKL .06 MEL 1.0 NV .25 (SCC merged in AKIEC label7)
mapping notes: MILK Keratoacanthoma->MAL_OTH(malignant,162); Ink-spot lentigo & mucosal melanotic macule -> NV; MILK SCC in situ -> AKIEC; BCN melanoma metastasis -> MEL (629)
## Cohort flow (from main pipeline log)
HAM: 11720 listed -> 11719 (1 other cleaning exclusion) ; 8837 lesions ; mal 2305 ; mel 1305
BCN: 18946 listed -> -314 Scar (unmapped) -> -1156 other cleaning -> 17476 (4981 les) -> -65 near-dup of HAM -> 17411 (4979 les); mal 9942 mel 4626
MILK: 10480 listed (5240 dermoscopic) -> -21 unmapped rare dx -> -68 other cleaning -> 5151 -> -985 id overlap with HAM -> -17 near-dup -> 4149 ; mal 3378 mel 197
PAD: 2298 -> -15 near-dup -> 2283 (1634 les; 1641 before) ; mal 1818 mel 52
## X1 ACK sensitivity PAD (all 18 runs mean; SD; breaks)
a.05 SRC main .2067 (.0756) ref .7572 br 1.0 | SRC ACK-benign .1468 (.0611) br .944 (n mal 1088 vs 1818)
a.05 WCP main .0147 (.0161) ref .9775 br 0 | WCP ACK-benign .0140 (.0171) br .056
a.10 SRC main .3188 / benign .2380 (br 1.0/.889) ; WCP main .0377 / benign .0305 (br .111/0) ref .948
single ConvNeXt s42 a.05 (lesion bootstrap 1000): SRC main .1029 (.0879-.1175) benign .0671 (.0517-.0839) ref .858 (.843-.872); WCP main .0072 (.0037-.0114) benign .0083 (.0036-.0144) ref .989 (.984-.993)
single a.10: SRC main .1414 (.1256-.1578) benign .0928 (.0743-.1120) ref .788; WCP main .0116 (.007-.0168) benign .0129 (.0068-.0209) ref .982
## X2 mixed models (REML; WCP - SRC effect, 95% CI)
spec A (rand intercept model; fixed site+seed): a.05 singular; a.10 miss -0.161 (-0.200,-0.122)
spec B (rand int model + vc seed-in-model; fixed site): a.05 miss -0.127 (-0.147,-0.107), ref +0.142 (0.116,0.169); a.10 miss -0.161 (-0.196,-0.126), ref +0.184 (0.144,0.225)
spec C (rand int + rand method slope by model; fixed site): a.05 miss -0.127 (-0.169,-0.085) p<1e-5, ref +0.142 (0.083,0.201); a.10 miss -0.161 (-0.237,-0.085) p=3e-5, ref +0.184 (0.102,0.267) p=1e-5 ; all converged
## Y1 domain-classifier specification (a.05, 54 runs): miss/mel/ref/break/domainAUC/ECE/ESS
default (logreg C.1 PCA64) .046/.080/.926/.37/.941/.014/27.8
sigmoid-calibrated logreg .057/.090/.912/.426/.936/.018/58.5
isotonic-calibrated logreg .051/.085/.919/.389/.948/.009/40.9
gradient boosting (PCA64) .080/.103/.888/.63/.967/.042/55.2
no PCA (full standardized embedding, logreg) .043/.068/.937/.278/.971/.024/24.4
by site miss/ref/break: gboost B .107/.845/.667 M .099/.869/.889 P .035/.950/.333; isotonic B .049/.902/.389 M .083/.883/.667 P .020/.972/.111; no_pca B .038/.938/.111 M .081/.888/.722 P .009/.985/0; sigmoid B .058/.893/.444 M .085/.882/.667 P .029/.963/.167
## Y2 excluded list (release_v2/excluded_images.csv) counts match pipeline log exactly
HAM 1 not dermoscopic; BCN 1470 unmappable + 65 near-dup; MILK 5240 not dermoscopic + 89 unmappable + 985 shared ID + 17 near-dup; PAD 15 near-dup
## Z1 capacity (label-free: refer top-b by score), pooled 54 runs; miss / mel miss / share of runs where 5% feasible at b / WCP flags infeasible
b.2 .747/.782/0/1.0 ; b.4 .523/.587/0/1.0 ; b.6 .326/.386/0/1.0 ; b.8 .157/.179/0/.889 ; b.9 .078/.075/0/.685
by site miss at b.8: B .142 M .160 P .169 ; b.9: .077/.078/.079
oracle minimum referral r* to reach 5% miss (needs labels): B .937 (.914-.957) M .933 (.921-.950) P .942 (.913-1.0); WCP referral .909/.890/.978; SRC .764/.829/.757
=> no capacity <=90% can meet 5% at any external site in any run; WCP refusal (ref > b) flagged infeasibility in 100% of runs at b<=.6, 89% at .8, 69% at .9
## Z2 few-shot (50 draws, lesion-disjoint eval), pooled: miss / p97.5 / mel / referral / break
n5,n10: FEWSHOT k=0 -> refer all (miss 0, ref 1.0); hybrid same
n20 FEWSHOT .054/.213/.057/.929/.391 ; HYBRID min(WCP,fewshot) .014/.074/.019/.977/.070
n50 FEWSHOT .042/.121/.041/.946/.331 ; HYBRID .012/.058/.016/.981/.043
n100 FEWSHOT .050/.109/.050/.935/.454 ; HYBRID .015/.061/.019/.977/.058
WCP alone .046/.160/.081/.926/.37 ; SRC .173/.359/.193/.783/.963
## Z3 melanoma (mean over 18 runs, 95% bootstrap CI over runs), mel miss / mal miss / referral / mel break
BCN n4626: SRC .157 (.121-.202) ; WCP .052 (.032-.074)/.046/.909/.389 ; WCP dual .037 (.023-.053)/.034/.931/.333
MILK n197: SRC .143 (.127-.159) ; WCP .136 (.091-.187)/.077/.890/.778 ; WCP dual .085 (.052-.126)/.026/.949/.722
PAD n52: SRC .277 (.215-.342) ; WCP .054 (.026-.088)/.015/.978/.333 ; WCP dual .043 (.017-.075)/.008/.987/.278
SRC dual: B .143 M .124 P .243
## Z4 shift signals: OOD AUROC (HAM test vs external) / AUPRC / AUROC for flagging SRC-missed malignant among cleared
domain .942/.976/.617 ; knn .789/.884/.591 ; entropy .624/.819/.478 ; conf .623/.813/.477
domain+knn .904/.952/.612 ; all four .811/.910/.540 ; knn+entropy .755/.875/.548
gated SRC (q=.5 of HAM-test signal): domain .002 miss/.997 ref/0 brk ; knn .014/.976/.074 ; knn+entropy .054/.928/.444 ; all4 .039/.949/.296 ; entropy .117/.855/.926 ; conf .116/.857/.944
q=.8: domain .005/.990/.019 ; knn .061/.910/.519 ; domain+knn .016/.972/.074
LOSO (choose combo,q on 2 sites, min referral with miss<=5%): held BCN -> all4 q.5 test .026/.960/.167 ; MILK -> knn+entropy q.5 .064/.919/.50 ; PAD -> all4 q.5 .043/.951/.333
## Z5 v1 (discarded: threshold from calibration LOO kNN biased -> control false alarms 62-95%)
## Z5b sequential monitoring (Bernoulli CUSUM p0=.05 p1=.20, h tuned for <=5% false alarm over 2,500 images on reference half A of HAM test; stream: 500 HAM test (half B) then 2,000 new-site images; 20 streams per run-site)
knn: detected .928/.931/.956 (B/M/P); median delay 24/34/27 images (p90 106/133/77); false alarm before change .056/.069/.044; control (2,500 HAM-only, half B) false alarm .214/.264/.225; malignant missed by SRC before alarm 5.4/7.3/6.8
entropy: detected .739/.850/.967; delay 78/93/38.5; missed 49/50/16 ; score-rate monitor: detected .236/.728/.178; delay 126/133/168; missed 155/102/258

## L1 Leakage audit, seeds 42-44 (image-level "leaky" vs lesion-level split; HAM10000 internal test and calibration sets)
Kaggle notebook "SkinCancer Referral Q1 - leakage audit seeds 43 44", Version 3 (GPU T4 x2, 6,749 s). Seed 42 from the main pipeline; EfficientNet-B3 in fp32.
model,seed,test_balacc_leaky,test_balacc_lesion,test_diff_pts,cal_balacc_leaky,cal_balacc_lesion,cal_diff_pts,auroc_leaky,auroc_lesion
resnet50,42,0.6698,0.6732,-0.34,0.7503,0.6599,9.04,0.9018,0.9128
resnet50,43,0.6238,0.7248,-10.10,0.6885,0.6571,3.14,0.8718,0.9242
resnet50,44,0.7157,0.6896,2.61,0.6952,0.6809,1.43,0.8990,0.8913
mobilenetv2,42,0.5697,0.5556,1.41,0.5857,0.5841,0.16,0.8486,0.8606
mobilenetv2,43,0.5661,0.5731,-0.70,0.6035,0.5576,4.59,0.8780,0.8676
mobilenetv2,44,0.5591,0.5749,-1.58,0.5311,0.5280,0.31,0.8269,0.8462
xception,42,0.6750,0.6469,2.81,0.7161,0.6753,4.08,0.8540,0.8888
xception,43,0.7193,0.6649,5.44,0.7258,0.6441,8.17,0.9188,0.8996
xception,44,0.6960,0.6768,1.92,0.7001,0.6661,3.40,0.9168,0.8922
efficientnet_b3,42,0.5715,0.5683,0.32,0.6263,0.5821,4.42,0.8444,0.8359
efficientnet_b3,43,0.6198,0.6010,1.88,0.6157,0.5465,6.92,0.8690,0.8332
efficientnet_b3,44,0.6017,0.5600,4.17,0.5608,0.5029,5.79,0.8399,0.7854
Summary over 12 pairs: test difference mean +0.65 pts (range -10.10 to +5.44); calibration-set inflation in 12/12 pairs, mean +4.29 pts (0.16 to 9.04); AUROC difference -0.05 to +0.05.
