import pandas as pd
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

#Loading the dataset

df=pd.read_csv("diabetes.csv")
X=df.iloc[:,:-1]
y=df.iloc[:,-1]

#Creating LDA model
model=LinearDiscriminantAnalysis()
model.fit(X,y)

new_patient =pd.DataFrame(
    [[6, 148, 72, 35, 0, 33.6, 0.627, 50]],
    columns=X.columns
)
prediction=model.predict(new_patient)
print(prediction[0])