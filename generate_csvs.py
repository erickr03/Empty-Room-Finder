import glob
import os 
from clean_csv import clean_csv
import pandas as pd

def create_complete_semester_csv():
    # have logic to check if it already exists;? for now generate always
    
    # copied from cleaning.ipynb

    joined_files = os.path.join("raw_data", "*.csv")
    
    joined_list = glob.glob(joined_files)

    fall_26 = pd.concat(map(pd.read_csv, joined_list), ignore_index=True)
    
    fall_26.to_csv("fall_26.csv",index=False)