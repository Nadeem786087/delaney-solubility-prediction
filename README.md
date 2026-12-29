# Predicting aqueous solubility from six molecular descriptors

Download [delaney-processed.csv](https://raw.githubusercontent.com/deepchem/deepchem/master/datasets/delaney-processed.csv) from DeepChem. SHA-256 8c06a76f0c6487d29ab0f903e6a7a7139f189ab3c1178f159c8be8964602f189. Run `python benchmark.py delaney-processed.csv`.

Of 1,128 rows, 902 were used for development and 226 for evaluation. The split keeps identical trimmed SMILES together. Five-fold grouped model selection on development data yielded test RMSE of 1.159 log units for ridge regression and 0.975 for random forest. Corresponding R² values were 0.711 and 0.795. Both models exclude the ESOL estimate from predictors.

Grouping text strings does not establish chemical independence. Canonicalise structures and use scaffold groups to test performance on new chemical families. The revised neural notebook uses a separate validation split and has not been rerun. Keep its results separate from these baselines.

## Reproduce the analysis

Use Python 3.12 and run `python -m pip install -r requirements-checks.txt` before the benchmark. See [the recorded output](check.txt). To run [Molecular_Properties_for_Drug_Discovery.ipynb](Molecular_Properties_for_Drug_Discovery.ipynb), add Jupyter, TensorFlow, seaborn and matplotlib and keras-tuner. Run all cells in order with a fresh kernel. The original notebook used test data during model selection. No new neural performance is claimed.
