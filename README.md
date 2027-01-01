# Auditing a frozen classifier under temporal shift on ACS data
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25861875.svg)](https://doi.org/10.5281/zenodo.25861875)

Code for the paper "Auditing a frozen classifier under temporal shift on ACS data:
conformal coverage, calibration and subgroup failure, 2014–2023".

## Data

American Community Survey Public Use Microdata Sample, 1-year files for 2014–2019
and 2021–2023 (2020 is not used), 50 states. The files are public US Census Bureau
data, downloaded with the `folktables` Python package. No microdata files are stored
here; `results/` holds aggregated outputs only.

## Layout

| Path | Content |
|---|---|
| `notebooks/project2_acs_build_2014_2023_v1.ipynb` | Downloads, harmonises and caches the ACS data (executed) |
| `notebooks/project2_relp_repair_v1.ipynb` | Repairs the `RELP` code in the 2019 and later cache files, then runs the group-conditional arms (executed) |
| `notebooks/project2_relp_repair_v1_1.ipynb` | Same repair, then the 2014–2023 update-policy arms and rolling-origin runs that Step 6 reads (executed) |
| `notebooks/project2_full_policy_2014_2023_v1.ipynb` | 2014–2023 update-policy arms on their own (same code as in `relp_repair_v1_1`; no outputs) |
| `notebooks/project2_full_group_2014_2023_v2_with_zip.ipynb` | Group-conditional conformal arms |
| `notebooks/project2_label_heap_sensitivity_2014_2023_v2_with_zip.ipynb` | Label definition and income heap sensitivity |
| `notebooks/project2_occ_recode_sensitivity_v2_1.ipynb` | Occupation recode (crosswalk) sensitivity (executed) |
| `notebooks/project2_step4_split_smallcell_2014_2023_v2_with_download.ipynb` | Split design, small cells, alpha and minimum cell size |
| `notebooks/project2_step5_models_seeds_origins_2014_2023_v3.ipynb` | Model families, five seeds (including retrained arms) and later origins; its outputs are in `results/step5/` |
| `notebooks/project2_step5_models_seeds_origins_2014_2023_v2_executed.ipynb` | Earlier Step 5 run with outputs; retrained arms use one seed only |
| `notebooks/project2_step6_state_cluster_CI_2014_2023_v1.ipynb` | State-cluster intervals for policy and rolling-origin tables (executed) |
| `notebooks/project2_step8_final_reproducibility_2014_2023_v1.ipynb` | Independent recomputation of the 360 frozen-arm numbers |
| `notebooks/project2_step5_with_extensions_2014_2023.ipynb` | Step 5 with the paper's extensions: ten seeds, alpha sweep, retraining calibration share and later-origin policy arms; outputs in `results/step5_extensions/` |
| `notebooks/project2_checks_share_and_weights_2014_2023.ipynb` | Nominal-threshold share and person-weight checks; outputs in `results/checks/` |
| `notebooks/project2_checks_calibration_and_cells_2014_2023.ipynb` | Calibration decomposition, cell counts and class coverage; outputs in `results/checks/` |
| `notebooks/project2_appendix_extensions_2014_2023_v1.ipynb` | Source of the paper's three-origin oracle values and constant-dollar ECE of the nominal-trained model. Its policy and alpha parts are a later re-implementation; the paper's values for those come from `results/step5_extensions/`. Outputs in `results/appendix_extensions/` |
| `notebooks/project2_extra_checks_2014_2023_v1.ipynb` | Covariate and label shift, equal-TPR durability, class-wise against marginal |
| `notebooks/project2_baselines_wcp_aci_2014_2023_v3_selfcontained_zip.ipynb` | Weighted conformal and ACI baselines |
| `notebooks/project2_policy_arms_v2.ipynb` | Earlier 2014–2018 update-policy run with a RAC1P group-set audit (executed) |
| `notebooks/project2_v30_50states.ipynb` | 50-state pipeline on 2014–2018 data, including the SHAP supplement (executed) |
| `notebooks/project2_v30_50states_with_shap_export.ipynb` | Same notebook with an added export cell (not executed) |
| `figures/make_F8_F9.py` | Split-design and model-family figures from the saved CSVs |
| `scripts/power_simulation.py` | Power figures for Appendix C |
| `figures/` | Scripts that draw Figures 1–7 from `results/` |
| `results/` | Aggregated result CSVs; `ESM_1.csv` is Online Resource 1 |

## How to run

```
pip install -r requirements.txt
python scripts/power_simulation.py
cd figures
python make_F1_F3_F5_F6.py
python make_F2.py
python make_F7.py
python make_F8_F9.py
python make_F4.py
```

Figures are written to `figures/out/`.

The notebooks were written for Google Colab. Run the build notebook first, then one of
the `relp_repair` notebooks. The later 2014–2023 notebooks need the repaired cache
(`acs_cached_data_repaired.zip`), in which the `RELP` code for 2019 onwards has been
corrected. Step 6 also needs the policy and rolling-origin CSVs written by
`project2_relp_repair_v1_1.ipynb`. The v30 notebook asks
for `Data_folktable.zip` and can also download the ACS data online.

## Versions

Pinned in `requirements.txt` (matplotlib is not pinned). The v30 notebook ran on
Python 3.13.18 with these pins. The Step 8 recomputation ran on Python 3.13.18 with
numpy 2.4.6 (xgboost 3.4.1, scikit-learn 1.6.1, pandas 2.2.3, scipy 1.16.3).
