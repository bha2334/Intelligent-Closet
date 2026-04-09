import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from app.models.color_datasets import DATA

X = np.array([d[0] for d in DATA])
y = np.array([d[1] for d in DATA])

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)

def predict_color(rgb):
    rgb = np.array(rgb).reshape(1, -1)
    return model.predict(rgb)[0]