import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score,recall_score,precision_score

data = pd.read_csv('diabetes.csv')
X=data.iloc[:,:-1]
y=data.iloc[:,-1]

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.3)

model = GaussianNB()
model.fit(x_train,y_train)
pred = model.predict(x_test)

print("Accuracy", accuracy_score(y_test,pred))
print("Recall", recall_score(y_test,pred, average='weighted'))
print("Precission", precision_score(y_test,pred, average='weighted'))