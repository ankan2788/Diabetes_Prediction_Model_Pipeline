from setuptools import find_packages,setup
from typing import List 

def get_requirments()->List[str]:
    requirements_lst:List[str]=[]  
    try:
        
        with open("requirements.txt","r") as file:
            lines=file.readlines()
            for lines in lines:
                requirements=lines.strip() ## to ignore empty lines
                
                if requirements and requirements !='-e .':
                    requirements_lst.append(requirements)  
               
    except FileNotFoundError:
        print("file not found") 
        
    return requirements_lst

setup(
    name="Diabetes-Prediction-mlops",
    version="0.0.1",
    author="Ankan",
    packages=find_packages(),
    install_requires=get_requirments()
    
)