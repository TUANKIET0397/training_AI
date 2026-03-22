import pandas as pd
from sklearn.model_selection import train_test_split 
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load data
df = pd.read_csv("customer_behavior.csv")

# Drop ID
df = df.drop("customer_id", axis=1)

# Encode categorical columns
le = LabelEncoder()
categorical_cols = ["gender", "city", "favorite_category", "device"]

for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

# Split X, y
X = df.drop("purchased", axis=1)
y = df["purchased"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
acc = accuracy_score(y_test, y_pred)
print("Accuracy:", acc)

# Save model
joblib.dump(model, "model.pkl")

print("Model saved!")