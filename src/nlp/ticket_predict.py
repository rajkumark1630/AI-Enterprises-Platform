import joblib
from pathlib import Path




ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT / "artifacts" / "nlp"




class TicketPredictor:


    def __init__(self):


        self.models = {}


        for target in [
            "category",
            "intent",
            "priority",
            "sentiment"
        ]:


            self.models[target] = joblib.load(
                MODEL_PATH / f"{target}_model.pkl"
            )


    def predict(self, ticket_text):


        result = {}


        for target, model in self.models.items():


            prediction = model.predict(
                [ticket_text]
            )[0]


            result[target] = prediction


        return result




if __name__ == "__main__":


    predictor = TicketPredictor()


    sample_ticket = (
        "My payment was deducted twice. "
        "Please refund my money."
    )


    result = predictor.predict(sample_ticket)


    print("\nTICKET ANALYSIS")
    print("================")


    print("Ticket:", sample_ticket)


    for key, value in result.items():
        print(f"{key}: {value}")