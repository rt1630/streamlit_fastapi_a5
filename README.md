# ML Ops Course Project
## Assignment 5 

An app using FastAPI ( backend )  and StreamLit ( frontend ) to predict positive or negative reviews based on a trained model using Docker container. It also does analysis of Data Drift and Target Drift Analysis

## Directories
- `fastapi_app` -- Directory for the code related for FastAPI setup ( backend )
- `monitoring`  -- Directory for the code related for StreamLit setup ( frontend )
- `logs` -- Results of prediction request and response are saved


## Files
- `fastapi_app/app/requirments.txt` — python libraries needed 
- `fastapi_app/app/sentiment_model.pkl` — model saved.
- `fastapi_app/app/main.py` —  code that does the prediction based on the request. Called by Streamlit app 
- `fastapi_app/app/imdb_dataset.csv` — dataset source. https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews ( file is renamed to imdb_dataset.csv ) 
- `fastapi_app/DockerFile` - Docker file with instructions for docker setup for FastApi
- `fastapi_app/MakeFile` - MakeFile for DockerFile setup for FastApi

- `monitoring/app/requirments.txt` — python libraries needed 
- `monitoring/app/main.py` —  streamlit code that is the front end that calls the FastApi backend  
- `monitoring/DockerFile` - Docker file with instructions for docker setup for Streamlit 
- `monitoring/MakeFile` - MakeFile for DockerFile setup for Streamlit 

- `evaluate.py` - code that will make requests based on the data in test.json
- `test.json` - file with data to make requests to analyse model accuracy

## Prerequisites 
- Docker has to be installed on your computer. If not please download from https://www.docker.com 

## Setup & Run (local)

1. Clone the repo:

   `git clone git@github.com:rt1630/streamlit_fastapi_a5.git`

   `cd streamlit_fastapi_a5`

2. Setup Docker Image And Container For FastAPI

   `cd fastapi_app`

   `make build` 

   Run  Docker container 

   `make run` 

   Clean Docker Image 

   `make clean`
   
3. Setup Docker Images And Container For StreamLit 
    
   `cd monitoring`

   `make build` 

   Run  Docker container 

   `make run` 

   Clean Docker Image 

   `make clean`


## Endpoints ( For FastApi )

- `GET /health` → Returns a simple status response to confirm the service is running.
- `POST /predict` → Accepts a text input and outputs the predicted sentiment.
- `POST /predict_proba` → Provides the predicted sentiment along with its probability score.
- `GET /example` → Fetches a random review from the IMDB dataset for testing.



