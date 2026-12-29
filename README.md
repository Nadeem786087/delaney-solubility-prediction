# Predicting aqueous solubility from six molecular descriptors

How sensitive is estimated performance to the way molecules are split between training and testing? I compared fixed and tuned neural networks with two regression baselines. All models exclude the existing ESOL prediction from the inputs.

## Results

On the Delaney dataset, 902 records were assigned to development and 226 to evaluation. Identical trimmed SMILES strings were kept together. Neural model selection used a separate validation partition inside development. The fixed and tuned networks used the same training subset. The ridge and random forest models used grouped five-fold tuning on the development set.

| Model | Held-out RMSE, log units | R² |
|---|---:|---:|
| Ridge | 1.159 | 0.711 |
| Random forest | 0.975 | 0.795 |
| Fixed neural network | 0.878 | 0.834 |
| Tuned neural network | 0.874 | 0.835 |

The difference between the neural models was small on this split. The neural run used ten random configurations with two executions each. Model weights loaded for inference with an optimizer-state warning. No further training used that restored optimizer.

## Chemical scaffold sensitivity

[Three additional grouped splits](scaffold_results.txt) used RDKit Murcko scaffolds without stereochemistry. The 317 acyclic rows were treated as one group. Holding out 20% of scaffold groups produced unequal test sets of 97, 150 and 80 rows. Random forest RMSE ranged from 0.873 to 1.007. These additional runs evaluated the two classical methods only. The same dataset has been explored previously. Independent compound collections are needed to estimate performance on new chemical families.

## Reproduce

Download [delaney-processed.csv](https://raw.githubusercontent.com/deepchem/deepchem/master/datasets/delaney-processed.csv) from DeepChem to the repository root. Its SHA-256 is 8c06a76f0c6487d29ab0f903e6a7a7139f189ab3c1178f159c8be8964602f189.

```sh
python -m pip install -r requirements-neural.txt
python benchmark.py delaney-processed.csv
python scaffold.py delaney-processed.csv
jupyter notebook Molecular_Properties_for_Drug_Discovery.ipynb
```

Use a fresh Python 3.12 environment. Run notebook cells in order. Neural results may vary by platform. The tuner overwrites its local esol_local_tuning/esol_v2 experiment directory. Keep it separate from any previous runs. [Baseline output](check.txt) • [Scaffold code](scaffold.py). Code and documentation revised with AI assistance.
