import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix

data = pd.read_csv('diabetes.csv')
X = data.iloc[:,:-1]
y = data.iloc[:,-1]

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.3)
model = SVC()
model.fit(x_train,y_train)
pred = model.predict(x_test)

print(' accuracy', accuracy_score(y_test,pred))
print("\n Classification Report:", classification_report(y_test,pred))
print("\n Confussion Matrix", confusion_matrix(y_test,pred))
