from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

from preprocess import load_data, preprocess_data

# Load data
data = load_data(r"C:\Users\pawan\OneDrive\Desktop\AI_Intrusion_Detection\data\KDDTrain+.txt")

# Preprocess
X, y = preprocess_data(data)

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained and saved successfully!")