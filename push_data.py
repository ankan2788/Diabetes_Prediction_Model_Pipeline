import pymongo
import os 
import sys 
import json

from dotenv import load_dotenv
load_dotenv()


MONGO_DB_URL=os.getenv("MONGO_DB_URL")


import certifi 
ca=certifi.where()


import pandas as pd 
import numpy as np 
from DiabetesPrediction.exception.exception import Prediction_Exceptions 
from DiabetesPrediction.logging.logger import logging 


class Diabetes_Data_Extraction():
    def __init__(self):
       
       try:
           pass 
       except Exception as e:
           raise Prediction_Exceptions(e,sys)
    def csv_to_json_converter(self,file_path):
        try:
            data=pd.read_csv(file_path)
            data.reset_index(drop=True,inplace=True)
            records=list(json.loads(data.T.to_json()).values())
            return records
        except Exception as e:
            raise Prediction_Exceptions(e,sys)
        
        
    def transferred_data_to_mongodb(self,records,database,collection):
        try:
            self.records =records
            self.collection=collection
            self.database=database
            
            self.mongo_client=pymongo.MongoClient(MONGO_DB_URL)
            self.database=self.mongo_client[self.database]
            
            self.collection=self.database[self.collection]
            self.collection.insert_many(self.records)
            return len(self.records)
        except Exception as e :
            raise Prediction_Exceptions(e,sys)
            
            
           
if __name__=='__main__':
    
    FILE_PATH ="Diabetes_data/Diabetes.csv"
    DATABASE="Ankan"
    collection="Diabetes-Prediction-Model"
    network_obj=Diabetes_Data_Extraction()
    records=network_obj.csv_to_json_converter(file_path=FILE_PATH)
    len_of_records=network_obj.transferred_data_to_mongodb(records=records,database=DATABASE,collection=collection)
    print(len_of_records)
           
    


