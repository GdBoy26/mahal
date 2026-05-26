import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,recall_score,precision_score
from sklearn.preprocessing import StandardScaler

data = pd.read_csv('diabetes.csv')
X=data.iloc[:,:-1]
y=data.iloc[:,-1]

scale = StandardScaler()

X = scale.fit_transform(X)

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = LogisticRegression()
model.fit(x_train,y_train)
pred = model.predict(x_test)
print("Logistic Regression")
print("accuracy", accuracy_score(y_test,pred))
print("recall", recall_score(y_test,pred))
print("precision", precision_score(y_test,pred))