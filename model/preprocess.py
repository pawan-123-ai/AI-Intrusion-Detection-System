import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data(path):
    data = pd.read_csv(path, header=None)
    return data

def preprocess_data(data):
    df = data.copy()

    df = df.iloc[:, :-1]

    categorical_columns = [1, 2, 3]

    for col in categorical_columns:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    y = LabelEncoder().fit_transform(y)

    return X, y