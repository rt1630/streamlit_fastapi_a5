#!/usr/bin/env python

import sys
import os
import random
import pandas as pd
from datetime import datetime
import joblib
import json
import warnings
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

warnings.filterwarnings("ignore")

app = FastAPI ( title = "Assignment 5")

model = None 
dset_df = None 


LOG_DIR = os.getenv("LOG_DIR", "/app/logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_file_name = os.path.join(LOG_DIR, "prediction_logs.json")


try : 
    model_name = './sentiment_model.pkl'
    model = joblib.load(model_name)
    print ( F"Model {model_name} Loaded Successfully.")
except FileNotFoundError  :
    print ( F"Error : Model file {model_name} not found. Please run the train.py script first to regenerate the model file.")
    

try : 
    file_name = './imdb_dataset.csv'
    dset_df = pd.read_csv ( file_name )
    print ( F"DataReview File {file_name} Loaded Successfully.")
except FileNotFoundError  :
    print ( F"Error : DataReview File {file_name} not found.")
    


class TextIn(BaseModel):
    text: str
    true_sentiment: str = None


@app.on_event("startup")
def startup_event() :

    if model is None : 
        print ( "WARNING: Model is not loaded. Prediction endpoints will not work.")
    if dset_df is None :
        print ( "WARNING: DataSet not loaded for sample example. Example run will not work.")
    



@app.get("/health") 
def health_check() : 
    return { "status:ok" }



@app.post("/predict")
def predict_sentiment( input: TextIn ) :

    if model is None :
        raise HTTPException ( 
            status_code = status.HTTP_503_SERVICE_UNAVAILABLE,
            detail = "Model is not loaded. Cannot make predictions."
        )

    pred_data = model.predict( [ input.text ])
    pred = pred_data[0]

    entry = {
        "timestamp"   :  datetime.now().strftime('%Y%m%d %H:%M:%S'),
        "request_text": input.text,
        "predicted_sentiment": pred,
        "true_sentiment": input.true_sentiment
    }

    with open(log_file_name, "a") as fdl:
        json.dump(entry, fdl)
        fdl.write("\n")

    return  { "sentiment" : pred } 


@app.post( "/predict_proba")
def predict_sentiment_with_proba ( input: TextIn ) :

    if model is None :
        raise HTTPException ( 
            status_code = status.HTTP_503_SERVICE_UNAVAILABLE,
            detail = "Model is not loaded. Cannot make predictions."
        )

    probs = model.predict_proba([input.text])[0]
    #print ( probs )
    best_index = probs.argmax()
    #print ( model.classes_ )
    prob_class = model.classes_[best_index]
    prob_num = float(probs[best_index])

    return { "sentiment" : prob_class, "probability": prob_num }



@app.get("/example")
def sample_example () : 

    total_size = dset_df.shape[0]
    rand_num = random.randint(0,total_size)
    review = dset_df.loc[rand_num,'review']
    return { "review" : review } 
    
