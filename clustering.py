import pandas as pd
from sklearn.cluster import KMeans,AgglomerativeClustering,DBSCAN
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

data = pd.read_csv('diabetes.csv')
X=data.iloc[:,:-1]
X= StandardScaler().fit_transform(X)

model = {
    'KMeans': KMeans(),
    "Agglo": AgglomerativeClustering(),
    'DBSCAN': DBSCAN()
}

for name,model in model.items():
    pred = model.fit_predict(X)
    plt.figure()

    plt.scatter(X[:,0],X[:,1],c=pred)
    plt.title(name)

plt.show()