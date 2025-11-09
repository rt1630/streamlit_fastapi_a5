#!/usr/bin/env python

import os
import sys
import random
import pandas as pd
import joblib
import json
import warnings
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
import streamlit as st 

warnings.filterwarnings("ignore")


LOG_DIR = os.getenv("LOG_DIR", "/app/logs")
os.makedirs(LOG_DIR, exist_ok=True)
log_file_name = os.path.join(LOG_DIR, "prediction_logs.json")
IMDB_DIR = os.getenv("IMDB_DIR", "/app/")
imdb_data = os.path.join ( IMDB_DIR, "imdb_dataset.csv" )

imdb_dset_df = None 
logs_dset_df = None 

if __name__ == '__main__' :

    st.set_page_config(page_title="Movie Review Sentiment Analyzer")
    st.title("Movie Review Sentiment Analyzer")
    st.write(
        "This is a app that uses MultinomialNB to predict if a review is positive or negative"
    )

    if os.path.exists ( imdb_data ) :
        imdb_dset_df = pd.read_csv ( imdb_data )
        print ( imdb_dset_df.shape )
    else : 
        st.error ("No IMDB Data Set Found")

    logs_data_list = list()
    if os.path.exists ( log_file_name ) :
        with open ( log_file_name, 'r' ) as fdl :
            for line in fdl :
                rec = json.loads ( line )
                logs_data_list.append ( rec )
    logs_dset_df = pd.DataFrame ( logs_data_list )
    print ( logs_dset_df.shape )

    st.header ( 'Data Drift Graph')
    imdb_dset_df["length"] = imdb_dset_df["review"].astype(str).apply(len)
    logs_dset_df["length"] = logs_dset_df["request_text"].astype(str).apply(len)

    fig, ax = plt.subplots(figsize=(12, 4))
    sns.histplot(imdb_dset_df["length"], bins=100, color="red",   label="IMDB Data", kde=False, ax=ax)
    sns.histplot(logs_dset_df["length"], bins=100, color="green",   label="User Data", kde=False, ax=ax)

    ax.set_title("Length of IMDB Data vs User Data")
    ax.set_xlabel("Lenght of IMDB Data/User Data")
    ax.set_ylabel("Count")
    ax.legend()
    st.pyplot(fig)


    st.header("Target Drift")
    logs_pred_counts = logs_dset_df["predicted_sentiment"].value_counts()
    imdb_review_counts = logs_dset_df["true_sentiment"].value_counts()
    print ( logs_pred_counts )
    print ( imdb_review_counts )
    drift_df = pd.DataFrame({"logs_pred": logs_pred_counts, "imdb_review": imdb_review_counts}).fillna(0)
    print ( drift_df )
    st.bar_chart(drift_df)

    accurracy = accuracy_score(logs_dset_df["true_sentiment"], logs_dset_df["predicted_sentiment"])
    if accurracy < 0.8:
        st.error( F"WARNING : Model Accuracy {accurracy*100} %")
    else:
        st.info( F"Model Accuracy {accurracy*100} %") 
