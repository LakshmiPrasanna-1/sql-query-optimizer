import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

def extract_features(sql):
    sql_lower = sql.lower()
    return {
        "joins": sql_lower.count("join"),
        "filters": sql_lower.count("where") + sql_lower.count("having"),
        "selects_all": 1 if "select *" in sql_lower else 0,
        "has_groupby": 1 if "group by" in sql_lower else 0,
    }

# Load data
df = pd.read_csv("data/queries.csv")

# Extract features from each query
features = df["query"].apply(extract_features).apply(pd.Series)
print("Features extracted:")
print(features)

# X = input features, y = what we want to predict
X = features
y = df["execution_ms"]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Test accuracy
predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)
print(f"\nModel trained!")
print(f"Average prediction error: {error:.1f} ms")

# Save model so other files can use it
with open("ml/model.pkl", "wb") as f:
    pickle.dump(model, f)
print("Model saved to ml/model.pkl")

# Quick test — predict cost of a new query
test = pd.DataFrame([{"joins": 2, "filters": 1, "selects_all": 1, "has_groupby": 0}])
predicted = model.predict(test)[0]
print(f"\nTest prediction:")
print(f"Query with 2 joins, 1 filter → estimated {predicted:.0f} ms")