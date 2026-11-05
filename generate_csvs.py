import glob
import os 
from clean_csv import clean_csv
import pandas as pd
from settings import Settings

settings = Settings()
settings.load_settings_json()

def create_complete_semester_csv():
    # have logic to check if it already exists;? for now generate always
    
    # copied from cleaning.ipynb

    joined_files = os.path.join("raw_data", "*.csv")
    
    joined_list = glob.glob(joined_files)

    fall_26 = pd.concat(map(pd.read_csv, joined_list), ignore_index=True)
    
    #fall_26.to_csv("fall_26.csv",index=False)
    filename = settings.get_clean_filename()

    fall_26_cleaned = clean_csv(fall_26, is_csv=False)
    fall_26_cleaned.to_csv(filename,index=False)


def generate_rooms(filename):

    df = pd.read_csv(filename)
    unique = pd.DataFrame(df['location'].unique())
    unique.to_csv('full_rooms.csv', index=False)

