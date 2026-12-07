import pandas as pd
import matplotlib.pyplot as plt
import joblib


from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler




ROOT = Path(__file__).resolve().parents[2]


MODEL_PATH = ROOT / "artifacts" / "ml"
DATA_PATH = ROOT / "data" / "raw"
CHART_PATH = ROOT / "reports" / "charts"


CHART_PATH.mkdir(parents=True, exist_ok=True)




def churn_evaluation():


    results = pd.read_csv(
        MODEL_PATH / "churn_results.csv"
    )


    results.plot(
        x="Model",
        y=["F1", "ROC_AUC"],
        kind="bar",
        figsize=(9, 5)
    )


    plt.title("Churn Model Performance")
    plt.ylabel("Score")
    plt.ylim(0, 1.05)
    plt.xticks(rotation=15)
    plt.tight_layout()


    plt.savefig(
        CHART_PATH / "06_churn_performance.png"
    )


    plt.close()


    print("Churn evaluation chart created")




def revenue_evaluation():


    results = pd.read_csv(
        MODEL_PATH / "revenue_results.csv"
    )


    results.plot(
        x="Model",
        y=["MAE", "RMSE"],
        kind="bar",
        figsize=(9, 5)
    )


    plt.title("Revenue Model Error Comparison")
    plt.ylabel("Prediction Error")
    plt.xticks(rotation=15)
    plt.tight_layout()


    plt.savefig(
        CHART_PATH / "07_revenue_performance.png"
    )


    plt.close()


    print("Revenue evaluation chart created")




def cluster_elbow():


    customers = pd.read_csv(
        DATA_PATH / "customers.csv"
    )


    features = customers[[
        "age",
        "monthly_spend",
        "tenure_months",
        "support_calls",
        "last_purchase_days"
    ]]


    scaler = StandardScaler()


    scaled = scaler.fit_transform(features)


    inertia_values = []


    for k in range(1, 11):


        model = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=10
        )


        model.fit(scaled)


        inertia_values.append(
            model.inertia_
        )


    plt.plot(
        range(1, 11),
        inertia_values,
        marker="o"
    )


    plt.title("K-Means Elbow Method")
    plt.xlabel("Number of Clusters")
    plt.ylabel("Inertia")
    plt.tight_layout()


    plt.savefig(
        CHART_PATH / "08_elbow_method.png"
    )


    plt.close()


    print("Elbow chart created")




def main():


    churn_evaluation()


    revenue_evaluation()


    cluster_elbow()


    print("\nML EVALUATION COMPLETED!")




if __name__ == "__main__":
    main()