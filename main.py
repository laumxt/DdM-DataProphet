from fastapi import FastAPI, Request
from schemas import CustomerFeatures, PredictionResponse
import joblib
from contextlib import asynccontextmanager
import pandas as pd
from fastapi.responses import HTMLResponse


@asynccontextmanager 
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("model.joblib")
    yield

app = FastAPI(
    lifespan=lifespan
#    title = "DataProphet API",
#    description = "API to predict the year of platation of a tree",
#    version = "1.0.0"

    )
    

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def get_html():
    with open("index.html", "r") as file:
        contenido = file.read()
    return HTMLResponse(content=contenido)

@app.post("/api/predict")
def predict(request: Request, feature: CustomerFeatures):
    model = request.app.state.model
    
    data = {
        "genre_bota":[feature.genre_bota],
        "espece" : [feature.espece],
        "stadededeveloppement":[feature.stadededeveloppement],
        "hauteurarbre":[feature.hauteurarbre],
        "typenature":[feature.typenature],
        "latitude":[feature.latitude],
        "longitude":[feature.longitude] 
        }
    
    df = pd.DataFrame(data)
    
    prediction = model.predict(df)[0]
    return PredictionResponse(prediction=prediction,
                              label = "Année de plantation estimée :"+str(round(prediction)))








