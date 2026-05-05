**UKB Chronic Disease Progression — LMS Score & Longitudinal Survival Analyses**

**Overview**
- **Purpose**: Implement and evaluate an IRT-derived Latent Multimorbidity Severity (LMS) score using UK Biobank disease indicators, then assess longitudinal progression and mortality associations using mixed-effects and survival models.
- **Key outputs**: LMS item parameters, person-level LMS scores across waves, trajectory slope estimates, Cox and random-forest survival results, cluster-stratified social gradient analyses.

**Repository Structure (important files & folders)**
- **data/**: raw and derived data (gitignored). See `.gitignore` for excluded directories.
- **res/**: results and intermediate outputs (gitignored).
- **src/**: analysis notebooks and helper scripts. Notebooks to inspect and run:
  - [src/00_data_description.ipynb](src/00_data_description.ipynb)
  - [src/01_00_LMS_score.ipynb](src/01_00_LMS_score.ipynb)
  - [src/02_01_joint_longitudinal_survival_model.ipynb](src/02_01_joint_longitudinal_survival_model.ipynb)
  - [src/02_02_random_forest_survival_model.ipynb](src/02_02_random_forest_survival_model.ipynb)
- **src/params.py**: central paths and configuration (update `CH2_DATA_DIR` if your data lives elsewhere). See [src/params.py](src/params.py)
- **src/utils.py**: small helper utilities (eg. withdraw list filter). See [src/utils.py](src/utils.py)

**Notes about versioning & ignored files**
- The project intentionally excludes large data and result folders from version control. See `.gitignore` entries for `/data`, `/res`, and generated caches: [.gitignore](.gitignore)

**Notebooks & What They Do**
- **00_data_description.ipynb**: Data merges and creation of analysis-ready tables, follow-up/censoring windows (5- and 10-year), and death/event variables. See [src/00_data_description.ipynb](src/00_data_description.ipynb)
- **01_00_LMS_score.ipynb**: Computes LMS via a 2PL IRT approach implemented from first principles (sigmoid, per-person posterior, logistic fitting of item parameters). Produces person-level scores and item parameters.
- **02_01_joint_longitudinal_survival_model.ipynb**: Builds longitudinal data frames, fits linear mixed-effects models for LMS trajectories and links slopes with Cox-style survival analyses to evaluate social determinants.
- **02_02_random_forest_survival_model.ipynb**: Random-forest based survival modelling (SHAP used for interpretation).

**Data and paths**
- The notebooks rely on local data paths configured in `src/params.py` (`CH2_DATA_DIR` and `DATA_DIR`). Update those paths if your data is placed elsewhere.
- Many intermediate files and saved objects (pickles, CSVs, RDS) are stored under `res/LMS/<date>/data/` and are not tracked by git, as per requirements by the UK Biobank.

**Dependencies**
- **Python**: 3.8+ recommended (we use 3.13.9 in development).
- **Pinned packages**: see [requirements.txt](requirements.txt)
- **Survival analysis**: the notebooks use `lifelines` for Cox/KM analysis and `sksurv` from `scikit-survival` for random survival forests (which is not included in the main analysis).
- **Optional / interpretation**: `shap` is used in the random-forest notebook.

Install the pinned runtime dependencies with:

```bash
python -m pip install -r requirements.txt
```


**How to run**
- Launch JupyterLab or Jupyter Notebook in repository root and open the notebooks under `src/`:

```bash
jupyter lab
```

- The notebooks set the working directory to `src/` on load (see top cells), so running cells should find `params.py` and `utils.py` automatically. Ensure `CH2_DATA_DIR` in `src/params.py` points to your local data directory.

**Schematic plan plot**
- Project schematic (embedded below):

  ![Research schematic plan](files/illurstration_research_schematic_plan.svg)

  If you prefer the image stored under `res/figures/`, I can move it and update this README accordingly.

**Reproducibility notes**
- Intermediate binary files (pickles, RDS) are used for speed and are stored in `res/`. Full raw UK Biobank data are not included here and must be provided per data access rules.
- The repository includes references to some R scripts used for joint modelling in `res/LMS/.../joint_model/` — these are results and helper scripts (not used in the analysis notebooks) but can be shared if needed.

**Contact & citation**
- If you use this code or the LMS concept, please cite the associated chapter/manuscript (contact the author for citation details: valler4044@gmail.com).

