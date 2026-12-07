import pandas as pd
import numpy as np
import joblib


from pathlib import Path


from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer


from sklearn.linear_model import (
    LogisticRegression,
    LinearRegression,
    Ridge,
    Lasso
)


from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


from sklearn.cluster import KMeans
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
    silhouette_score
)


from sklearn.base import clone




ROOT = Path(__file__).resolve().parents[2]


DATA_PATH = ROOT / "data" / "raw"
ARTIFACT_PATH = ROOT / "artifacts" / "ml"


ARTIFACT_PATH.mkdir(parents=True, exist_ok=True)




# =====================================
# 1. LOAD DATA
# =====================================


def load_data():


    customers = pd.read_csv(
        DATA_PATH / "customers.csv"
    )


    sales = pd.read_csv(
        DATA_PATH / "sales.csv"
    )


    print("Customer data loaded:", customers.shape)
    print("Sales data loaded:", sales.shape)


    return customers, sales




# =====================================
# 2. CREATE SYNTHETIC CHURN LABEL
# =====================================


def prepare_churn_data(customers):


    customers = customers.copy()


    customers["churn"] = (
        (
            (customers["support_calls"] >= 10) &
            (customers["last_purchase_days"] > 90)
        )
        |
        (customers["last_purchase_days"] > 140)
        |
        (customers["support_calls"] >= 13)
    ).astype(int)


    print("\nChurn Distribution:")
    print(customers["churn"].value_counts())


    return customers




# =====================================
# 3. CREATE PREPROCESSING PIPELINE
# =====================================


def create_preprocessor(X):


    numeric_features = X.select_dtypes(
        include=["number"]
    ).columns.tolist()


    categorical_features = X.select_dtypes(
        include=["object"]
    ).columns.tolist()


    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])


    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])


    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])


    return preprocessor




# =====================================
# 4. CHURN PREDICTION
# =====================================


def train_churn_model(customers):


    print("\n========== CHURN PREDICTION ==========")


    X = customers.drop(
        columns=["customer_id", "name", "churn"]
    )


    y = customers["churn"]


    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )


    preprocessor = create_preprocessor(X_train)


    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=1000
        ),


        "Decision Tree": DecisionTreeClassifier(
            max_depth=5,
            random_state=42
        ),


        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            random_state=42
        )
    }


    results = []


    best_f1 = -1
    best_model = None
    best_name = ""


    for name, model in models.items():


        pipeline = Pipeline([
            ("preprocessor", clone(preprocessor)),
            ("model", model)
        ])


        pipeline.fit(X_train, y_train)


        predictions = pipeline.predict(X_test)


        probabilities = pipeline.predict_proba(X_test)[:, 1]


        accuracy = accuracy_score(y_test, predictions)


        f1 = f1_score(
            y_test,
            predictions,
            zero_division=0
        )


        auc = roc_auc_score(
            y_test,
            probabilities
        )


        cv_scores = cross_val_score(
            clone(pipeline),
            X_train,
            y_train,
            cv=5,
            scoring="f1"
        )


        print("\nModel:", name)
        print("Accuracy:", round(accuracy, 3))
        print("F1 Score:", round(f1, 3))
        print("ROC AUC:", round(auc, 3))
        print("CV F1 Mean:", round(cv_scores.mean(), 3))


        print("Confusion Matrix:")
        print(confusion_matrix(y_test, predictions))


        results.append({
            "Model": name,
            "Accuracy": accuracy,
            "F1": f1,
            "ROC_AUC": auc,
            "CV_F1": cv_scores.mean()
        })


        if f1 > best_f1:
            best_f1 = f1
            best_model = pipeline
            best_name = name


    joblib.dump(
        best_model,
        ARTIFACT_PATH / "churn_model.pkl"
    )


    pd.DataFrame(results).to_csv(
        ARTIFACT_PATH / "churn_results.csv",
        index=False
    )


    print("\nBest Churn Model:", best_name)


    return best_model




# =====================================
# 5. REVENUE PREDICTION
# =====================================


def train_revenue_model(customers, sales):


    print("\n========== REVENUE PREDICTION ==========")


    revenue = sales.groupby(
        "customer_id"
    ).agg(
        total_revenue=("amount", "sum"),
        transaction_count=("transaction_id", "count"),
        average_order=("amount", "mean")
    ).reset_index()


    data = customers.merge(
        revenue,
        on="customer_id",
        how="left"
    )


    data[[
        "total_revenue",
        "transaction_count",
        "average_order"
    ]] = data[[
        "total_revenue",
        "transaction_count",
        "average_order"
    ]].fillna(0)


    X = data.drop(columns=[
        "customer_id",
        "name",
        "churn",
        "total_revenue",
        "transaction_count",
        "average_order"
    ])


    y = data["total_revenue"]


    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    preprocessor = create_preprocessor(X_train)


    models = {
        "Linear Regression": LinearRegression(),
        "Ridge Regression": Ridge(alpha=1.0),
        "Lasso Regression": Lasso(alpha=1.0, max_iter=5000)
    }


    results = []


    best_model = None
    best_rmse = float("inf")


    for name, model in models.items():


        pipeline = Pipeline([
            ("preprocessor", clone(preprocessor)),
            ("model", model)
        ])


        pipeline.fit(X_train, y_train)


        predictions = pipeline.predict(X_test)


        mae = mean_absolute_error(
            y_test, predictions
        )


        rmse = np.sqrt(
            mean_squared_error(y_test, predictions)
        )


        r2 = r2_score(
            y_test, predictions
        )


        print("\nModel:", name)
        print("MAE:", round(mae, 2))
        print("RMSE:", round(rmse, 2))
        print("R2 Score:", round(r2, 3))


        results.append({
            "Model": name,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })


        if rmse < best_rmse:
            best_rmse = rmse
            best_model = pipeline


    joblib.dump(
        best_model,
        ARTIFACT_PATH / "revenue_model.pkl"
    )


    pd.DataFrame(results).to_csv(
        ARTIFACT_PATH / "revenue_results.csv",
        index=False
    )




# =====================================
# 6. CUSTOMER SEGMENTATION
# =====================================


def customer_segmentation(customers):


    print("\n========== CUSTOMER SEGMENTATION ==========")


    features = customers[[
        "age",
        "monthly_spend",
        "tenure_months",
        "support_calls",
        "last_purchase_days"
    ]].copy()


    scaler = StandardScaler()


    scaled_data = scaler.fit_transform(features)


    scores = []


    for k in range(2, 7):


        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )


        labels = model.fit_predict(scaled_data)


        score = silhouette_score(
            scaled_data,
            labels
        )


        scores.append((k, score))


        print(
            "Clusters:", k,
            "Silhouette:", round(score, 3)
        )


    best_k, best_score = max(
        scores,
        key=lambda item: item[1]
    )


    print("\nBest cluster count:", best_k)


    final_model = KMeans(
        n_clusters=best_k,
        random_state=42,
        n_init=10
    )


    customers = customers.copy()


    customers["customer_segment"] = (
        final_model.fit_predict(scaled_data)
    )


    joblib.dump(
        scaler,
        ARTIFACT_PATH / "cluster_scaler.pkl"
    )


    joblib.dump(
        final_model,
        ARTIFACT_PATH / "kmeans_model.pkl"
    )


    customers.to_csv(
        ROOT / "data" / "processed" / "customer_segments.csv",
        index=False
    )


    return customers




# =====================================
# 7. MAIN EXECUTION
# =====================================


def main():


    customers, sales = load_data()


    customers = prepare_churn_data(customers)


    train_churn_model(customers)


    train_revenue_model(customers, sales)


    customer_segmentation(customers)


    print("\n================================")
    print("MACHINE LEARNING COMPLETED!")
    print("================================")


    print("Models saved in artifacts/ml")




if __name__ == "__main__":
    main()