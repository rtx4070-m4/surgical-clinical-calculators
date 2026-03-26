from sklearn.ensemble import RandomForestClassifier
import numpy as np

X = np.array([[65,1,2],[45,0,1],[80,1,3],[30,0,1]])
y = np.array([1,0,1,0])

model = RandomForestClassifier()
model.fit(X,y)

def predict(age, diabetes, asa):
    return int(model.predict([[age,diabetes,asa]])[0])
