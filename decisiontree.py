import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import BaggingClassifier,AdaBoostClassifier, RandomForestClassifier,StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,recall_score,precision_score,f1_score

data= pd.read_csv('diabetes.csv')
X=data.iloc[:,:-1]
y=data.iloc[:,-1]

x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.3)

model = {
    'Decision Tree': DecisionTreeClassifier(),
    'Bagging Classifier': BaggingClassifier(),
    'AdaBoosting Classifier': AdaBoostClassifier(),
    'Stacking Classifier': StackingClassifier(estimators=[('dt',DecisionTreeClassifier()),('rt',RandomForestClassifier())],final_estimator=LogisticRegression()),
    'Random Forest Classifier': RandomForestClassifier()
}

for name,model in model.items():
    model.fit(x_train,y_train)
    pred = model.predict(x_test)
    print('\n',name)
    print("accuracy", accuracy_score(y_test,pred))
    print("recall", recall_score(y_test,pred))
    print("precision", precision_score(y_test,pred))
    print("f1 score", f1_score(y_test,pred))