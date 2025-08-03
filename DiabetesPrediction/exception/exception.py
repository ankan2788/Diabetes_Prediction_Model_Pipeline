import sys
import os 
from DiabetesPrediction.logging import logger
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))




class Prediction_Exceptions(Exception):
    
    def __init__(self,error_message,error_details:sys):
        self.error_message = error_message
        _,_,exc_tb=error_details.exc_info()
        self.linno=exc_tb.tb_lineno
        self.file_name=exc_tb.tb_frame.f_code.co_filename
        
    def __str__(self):
        return f"error occured in python script name {self.file_name}  line no {self.linno} message {str(self.file_name)}"
        
if __name__=='__main__': 
    
    try:
        logger.logging.info("Enter the try block")
        a=1/0
        print("this will not be printed",a)
               
    except Exception as e:
        raise Prediction_Exceptions(e,sys)           