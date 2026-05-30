from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Input(BaseModel):
    symptoms: list[str]

@app.post("/predict")
def predict(data: Input):

    symptoms = set(data.symptoms)
    results = []

    if "itching" in symptoms and "hair_loss" in symptoms:
        results.append({"disease": "Mange (Scabies)", "confidence": 0.85})

    if "itching" in symptoms and "fleas" in symptoms:
        results.append({"disease": "Flea Allergy Dermatitis", "confidence": 0.80})

    if "odor" in symptoms and "swelling" in symptoms:
        results.append({"disease": "Bacterial Infection", "confidence": 0.75})

    if "redness" in symptoms and "scabs" in symptoms:
        results.append({"disease": "Fungal Infection", "confidence": 0.70})

    if not results:
        results.append({"disease": "Unknown / Mild irritation", "confidence": 0.40})

    results = sorted(results, key=lambda x: x["confidence"], reverse=True)

    return {"top_predictions": results}