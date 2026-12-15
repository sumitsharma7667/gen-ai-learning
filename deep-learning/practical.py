import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.DataFrame({
    "age": [22, 25, 28, 35, 40, 45, 24, 38, 42, 29, 33, 47],
    "salary": [25000, 30000, 35000, 75000, 110000, 140000,
               28000, 85000, 120000, 45000, 65000, 150000],
    "city": ["Delhi", "Delhi", "Pune", "Mumbai", "Mumbai", "Pune",
             "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai", "Pune"],
    "bought": [0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1],
})

X = df[["age", "salary", "city"]]
y = df["bought"]

# Pehle Train/Test split (Data Leakage se bachne ke liye)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["age", "salary"]),
        ("cat", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), ["city"]),
    ]
)

X_train_transformed = preprocessor.fit_transform(X_train)
X_test_transformed = preprocessor.transform(X_test)

print("Transformed feature names:", preprocessor.get_feature_names_out())
print("Shape before transform:   ", X_train.shape)
print("Shape after transform:    ", X_train_transformed.shape)
print("\nFirst 3 transformed rows:\n", X_train_transformed[:3].round(2))


ann_pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("ann", MLPClassifier(
            hidden_layer_sizes=(12, 6),  # 2 hidden layers: 12 neurons, phir 6 neurons
            activation="relu",
            max_iter=600,
            random_state=42
        )),
    ]
)

# Train karo
ann_pipeline.fit(X_train, y_train)

# Naye unseen customer par prediction test karo
new_customer = pd.DataFrame({
    "age": [26, 41],
    "salary": [32000, 115000],
    "city": ["Delhi", "Mumbai"],
})

print("\nNew customers:\n", new_customer)
print("Predicted class (0/1):", ann_pipeline.predict(new_customer))
print("Probability of buying:", ann_pipeline.predict_proba(new_customer)[:, 1].round(2))
print("Test set accuracy:    ", round(ann_pipeline.score(X_test, y_test), 2))



