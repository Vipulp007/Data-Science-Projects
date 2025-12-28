import json 
import pickle 
import numpy as np
__location = None
__data_columns = None
__model = None

def predict_price (location,total_sqft,bath,bhk):
    try:
        idx = __data_columns.index(location.lower())
    except:
       idx = -1
    length = len(__data_columns)
    x1 = np.zeros(length)
    x1[0]=total_sqft
    x1[1]=bath
    x1[2]=bhk
    if idx>=0:
        x1[idx]=1
    return __model.predict([x1])[0]

def load_location ():
   return __location

def load_data():
    global __data_columns
    global __location
    global __model
    with open("../column_json.json",'r') as f:
        __data_columns=json.load(f)['data_columns']
        __location = __data_columns[3:]
    with open ("../pickle_pointer.pickle","rb") as f:
       __model=pickle.load(f)
   
if __name__ == '__main__':
 print ("hello")
 load_data()
 print(len(__data_columns))
 print(predict_price('1st phase jp nagar',1000,2,2))