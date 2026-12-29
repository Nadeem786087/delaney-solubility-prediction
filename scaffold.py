"""Run with python scaffold.py delaney-processed.csv"""
import sys
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit, GroupKFold, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error, r2_score

df=pd.read_csv(sys.argv[1])
x=df[["Minimum Degree","Molecular Weight","Number of H-Bond Donors","Number of Rings","Number of Rotatable Bonds","Polar Surface Area"]]
y=df["measured log solubility in mols per litre"]
from rdkit import Chem
from rdkit.Chem.Scaffolds import MurckoScaffold
def scaffold(smiles):
    mol=Chem.MolFromSmiles(smiles.strip())
    if mol is None:raise ValueError("Invalid SMILES")
    # Treat every acyclic molecule as one group. This can produce unequal fold sizes.
    return MurckoScaffold.MurckoScaffoldSmiles(mol=mol,includeChirality=False) or "acyclic"
groups=df.smiles.apply(scaffold)
print("Acyclic records",sum(groups=="acyclic"))
assert groups.notna().all() and x.notna().all().all() and y.notna().all()
for tr,te in GroupShuffleSplit(n_splits=3,test_size=.2,random_state=42).split(x,y,groups):
    assert set(groups[tr]).isdisjoint(groups[te])
    print("Rows",len(x),"train",len(tr),"test",len(te),"scaffolds",groups.nunique())
    for model,grid in [(make_pipeline(StandardScaler(),Ridge()),{"ridge__alpha":[.1,1,10,100]}),
                       (RandomForestRegressor(n_estimators=200,random_state=42),{"min_samples_leaf":[1,3,6]})]:
        cv=GridSearchCV(model,grid,cv=GroupKFold(5),scoring="neg_root_mean_squared_error",error_score="raise")
        cv.fit(x.iloc[tr],y.iloc[tr],groups=groups.iloc[tr])
        p=cv.predict(x.iloc[te])
        print(type(model).__name__,cv.best_params_,"CV RMSE %.3f | test RMSE %.3f | test R2 %.3f"%(-cv.best_score_,root_mean_squared_error(y.iloc[te],p),r2_score(y.iloc[te],p)))
