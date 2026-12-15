import datetime
import os
import pickle

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping, TensorBoard
from tensorflow.keras.models import load_model


def main():
    # Reproducibility ke liye seeds
    np.random.seed(42)
    tf.random.set_seed(42)

    # 1. Sample dataset (Laptop Pro Warranty / Plan Upgrade: 1 = Yes, 0 = No)
    df = pd.DataFrame({
        "ram_gb": [
            8, 8, 16, 16, 32, 32, 8, 16,
            32, 16, 8, 32, 16, 8, 32, 16,
            8, 24, 32, 16, 8, 24, 32, 16,
        ],
        "storage_gb": [
            256, 512, 512, 1024, 1024, 2048, 256, 512,
            1024, 512, 256, 1024, 1024, 512, 2048, 512,
            512, 1024, 2048, 512, 256, 512, 1024, 1024,
        ],
        "brand": [
            "Dell", "HP", "Lenovo", "Dell", "HP", "Lenovo", "HP", "Dell",
            "Lenovo", "HP", "Dell", "Lenovo", "Dell", "HP", "Lenovo", "Dell",
            "HP", "Lenovo", "Dell", "HP", "Dell", "Lenovo", "HP", "Dell",
        ],
        "bought_plan": [
            0, 0, 1, 1, 1, 1, 0, 1,
            1, 0, 0, 1, 1, 0, 1, 1,
            0, 1, 1, 0, 0, 1, 1, 1,
        ],
    })

    X = df[["ram_gb", "storage_gb", "brand"]]
    y = df["bought_plan"].values

    # 2. Train / Test split (data leakage se bachne ke liye pehle split)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    # 3. Feature Transformation (Numeric -> StandardScaler, Categorical -> OneHotEncoder)
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), ["ram_gb", "storage_gb"]),
            ("cat", OneHotEncoder(sparse_output=False, handle_unknown="ignore"), ["brand"]),
        ]
    )

    # Sirf X_train par fit karo, phir X_train aur X_test ko transform karo
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)

    print("Original X_train shape:   ", X_train.shape)
    print("Transformed X_train shape:", X_train_proc.shape)
    print("Transformed columns:      ", preprocessor.get_feature_names_out())

    # 4. Preprocessor ko .pkl file mein save karo
    preprocessor_path = "preprocessor.pkl"
    with open(preprocessor_path, "wb") as f:
        pickle.dump(preprocessor, f)
    print(f"\nSaved preprocessor to '{preprocessor_path}'")

    # 5. ANN Model (Sequential + Dense): input_shape sirf pehli layer mein
    n_features = X_train_proc.shape[1]
    model = models.Sequential([
        layers.Dense(16, activation="relu", input_shape=(n_features,)),
        layers.Dense(8, activation="relu"),
        layers.Dense(1, activation="sigmoid"),
    ])

    model.compile(
        optimizer="adam",
        loss="binary_crossentropy",
        metrics=["accuracy"],
    )

    # 6. Callbacks: EarlyStopping + TensorBoard
    early_stop = EarlyStopping(
        monitor="val_loss",
        patience=8,
        restore_best_weights=True,
    )

    log_dir = os.path.join(
        "logs", "fit", datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    )
    tensorboard_cb = TensorBoard(log_dir=log_dir, histogram_freq=1)

    # 7. Train model
    print("\n--- Training ANN ---")
    model.fit(
        X_train_proc,
        y_train,
        epochs=60,
        batch_size=4,
        validation_split=0.2,
        callbacks=[early_stop, tensorboard_cb],
        verbose=1,
    )

    # Test set evaluation
    test_loss, test_acc = model.evaluate(X_test_proc, y_test, verbose=0)
    print(f"\nTest Loss: {test_loss:.4f} | Test Accuracy: {test_acc:.4f}")

    # 8. Model ko .h5 file mein save karo
    model_path = "laptop_plan_model.h5"
    model.save(model_path)
    print(f"Saved model to '{model_path}'")

    # 9. Saved .pkl aur .h5 load karke naye data par predict karo
    with open(preprocessor_path, "rb") as f:
        loaded_preprocessor = pickle.load(f)

    loaded_model = load_model(model_path)

    new_users = pd.DataFrame({
        "ram_gb": [8, 32, 16],
        "storage_gb": [256, 1024, 512],
        "brand": ["HP", "Lenovo", "Dell"],
    })

    new_users_proc = loaded_preprocessor.transform(new_users)
    probs = loaded_model.predict(new_users_proc, verbose=0).ravel()
    preds = (probs >= 0.5).astype(int)

    print("\n--- Inference Using Loaded .pkl + .h5 ---")
    for i, row in new_users.iterrows():
        print(
            f"User {i + 1} ({row['brand']}, {row['ram_gb']}GB RAM, {row['storage_gb']}GB SSD) "
            f"-> prob={probs[i]:.2f}, pred={preds[i]}"
        )

    # print(f"\nTo view TensorBoard logs, run:\n  tensorboard --logdir \"{log_dir}\"")


if __name__ == "__main__":
    main()
