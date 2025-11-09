#!/usr/bin/env python

import sys
import random
import pandas as pd
import joblib
import json
import warnings
import requests
import pdb 
from sklearn.metrics import accuracy_score

warnings.filterwarnings("ignore")



def read_test_file_data ( ) : 

    test_file_name = './test.json'
    with open ( test_file_name, 'r' ) as fdl :
        test_data = json.load ( fdl )
    return test_data 


if __name__ == '__main__' :

    test_data = read_test_file_data ()
    results_list = list()
    for rec in test_data :
        req_sent = { 'text' : rec['text'], 'true_sentiment': rec['true_label'] }
        req_url = "http://localhost:8000/predict"
        try:
            response = requests.post(req_url, json= req_sent)
            result = response.json()
            pred = result.get("sentiment")
        except requests.exceptions.RequestException as e:
            print(F"Error For Request {req_sent} -- {e}")
            pred = None 

        results_list.append ( { 'true_label' : rec['true_label'], 'pred_label' : pred })
    
    results_dset_df  = pd.DataFrame ( results_list )

    accurracy = accuracy_score(results_dset_df["true_label"], results_dset_df["pred_label"])

    print ( F"Accurracy {accurracy}")
    
    sys.exit(0)