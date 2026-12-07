import pandas as pd
import joblib


from pathlib import Path




ROOT = Path(__file__).resolve().parents[2]


DATA_PATH = ROOT / "data" / "raw"
MODEL_PATH = ROOT / "artifacts" / "ml"




class CustomerPrediction:


    def __init__(self):


        self.churn_model = joblib.load(
            MODEL_PATH / "churn_model.pkl"
        )


        self.revenue_model = joblib.load(
            MODEL_PATH / "revenue_model.pkl"
        )


        self.kmeans_model = joblib.load(
            MODEL_PATH / "kmeans_model.pkl"
        )


        self.cluster_scaler = joblib.load(
            MODEL_PATH / "cluster_scaler.pkl"
        )


    # -------------------------
    # Churn Prediction
    # -------------------------


    def predict_churn(self, customer):


        customer = pd.DataFrame([customer])


        prediction = self.churn_model.predict(
            customer
        )[0]


        probability = self.churn_model.predict_proba(
            customer
        )[0][1]


        result = {
            "churn_prediction": (
                "Will Churn" if prediction == 1
                else "Will Not Churn"
            ),
            "churn_probability": round(
                float(probability), 3
            )
        }


        return result


    # -------------------------
    # Revenue Prediction
    # -------------------------


    def predict_revenue(self, customer):


        customer = pd.DataFrame([customer])


        prediction = self.revenue_model.predict(
            customer
        )[0]


        return {
            "predicted_revenue": round(
                float(prediction), 2
            )
        }


    # -------------------------
    # Customer Segmentation
    # -------------------------


    def predict_segment(self, customer):


        features = pd.DataFrame([{
            "age": customer["age"],
            "monthly_spend": customer["monthly_spend"],
            "tenure_months": customer["tenure_months"],
            "support_calls": customer["support_calls"],
            "last_purchase_days": customer["last_purchase_days"]
        }])


        scaled = self.cluster_scaler.transform(
            features
        )


        segment = self.kmeans_model.predict(
            scaled
        )[0]


        return {
            "customer_segment": int(segment)
        }




# -------------------------
# TEST PREDICTIONS
# -------------------------


if __name__ == "__main__":


    predictor = CustomerPrediction()


    sample_customer = {
        "age": 30,
        "city": "Chennai",
        "plan": "Premium",
        "monthly_spend": 5000,
        "tenure_months": 24,
        "support_calls": 3,
        "last_purchase_days": 20
    }


    print("\nCUSTOMER INTELLIGENCE RESULTS")


    print("\nChurn Prediction:")
    print(predictor.predict_churn(sample_customer))


    print("\nRevenue Prediction:")
    print(predictor.predict_revenue(sample_customer))


    print("\nCustomer Segmentation:")
    print(predictor.predict_segment(sample_customer))