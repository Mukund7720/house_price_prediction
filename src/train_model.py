# ==========================================
# HOUSE PRICE PREDICTION 
# ==========================================

import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# 1️⃣ Load Dataset
data = fetch_california_housing(as_frame=True)
df = data.frame

# 2️⃣ Define Features and Target
X = df.drop(columns=['MedHouseVal'])
y = df['MedHouseVal']

# Convert value from $100,000 to INR (approx ₹83 = 1 USD)
y = y * 100000 * 83 / 1  # Now target in rupees

# 3️⃣ Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# 4️⃣ Preprocessing (Scaling)
numeric_features = X.columns
numeric_transformer = Pipeline(steps=[('scaler', StandardScaler())])
preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_transformer, numeric_features)
])

# 5️⃣ Choose Models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42),
    "XGBoost": XGBRegressor(objective='reg:squarederror', n_estimators=200, random_state=42)
}

# 6️⃣ Train and Evaluate
results = {}
for name, model in models.items():
    pipe = Pipeline(steps=[('preprocessor', preprocessor), ('model', model)])
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    results[name] = {'RMSE': rmse, 'MAE': mae, 'R2': r2}
    print(f"{name} → RMSE: ₹{rmse:,.0f}, MAE: ₹{mae:,.0f}, R²: {r2:.3f}")

# 7️⃣ Pick Best Model
best_model_name = min(results, key=lambda x: results[x]['RMSE'])
best_model = Pipeline(steps=[('preprocessor', preprocessor), ('model', models[best_model_name])])
best_model.fit(X, y)

print(f"\n✅ Best Model: {best_model_name}")
joblib.dump(best_model, "../models/house_price_model.joblib")
print("Model saved at models/house_price_model.joblib")

# 8️⃣ Visualization
if best_model_name in ["Random Forest", "XGBoost"]:
    importances = best_model.named_steps['model'].feature_importances_
    fi = pd.Series(importances, index=X.columns).sort_values(ascending=False)

    plt.figure(figsize=(8, 4))
    sns.barplot(x=fi, y=fi.index)
    plt.title(f"{best_model_name} Feature Importance (₹ House Value)")
    plt.xlabel("Importance Score")
    plt.ylabel("Feature")
    plt.tight_layout()
    plt.savefig("../models/feature_importance.png")
    plt.show()
