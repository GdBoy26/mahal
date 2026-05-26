import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Lasso
from sklearn.linear_model import Ridge
from sklearn.preprocessing import PolynomialFeatures

data = pd.read_csv('Salary_dataset.csv')
X=data.iloc[:,:-1]
y=data.iloc[:,-1]

model = LinearRegression()
model.fit(X,y)
print("Linear Regression", model.coef_)

model = Lasso()
model.fit(X,y)
print("Lasso Reg", model.coef_)

model = Ridge()
model.fit(X,y)
print("Ridge Reg", model.coef_)

poly = PolynomialFeatures(2)
X=poly.fit_transform(X)
model = LinearRegression()
model.fit(X,y)
print("Polynomial Regression", model.coef_)