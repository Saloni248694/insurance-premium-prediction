from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from config.database import prediction_collection
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse
from model.predict import predict_output, model, MODEL_VERSION


app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.get("/health")
def health_check():

    return {
        "status": "OK",
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }


@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: UserInput):

    try:

        user_input = {
            "bmi": data.bmi,
            "age_group": data.age_group,
            "lifestyle_risk": data.lifestyle_risk,
            "city_tier": data.city_tier,
            "income_lpa": data.income_lpa,
            "occupation": data.occupation
        }

        prediction = predict_output(user_input)

        save_data = {
            "input": data.model_dump(),
            "prediction": prediction
        }

        prediction_collection.insert_one(save_data)

        return prediction

    except Exception as e:

        return {
            "predicted_category": "Error",
            "confidence": 0.0,
            "class_probabilities": {},
            "error": str(e)
        }