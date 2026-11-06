import glob
import os 
from clean_csv import clean_csv
import pandas as pd
from settings import Settings , find_current_semester
from pathlib import Path

settings = Settings()


def create_complete_semester_csv():
    # have logic to check if it already exists;? for now generate always
    
    # copied from cleaning.ipynb

    joined_files = os.path.join("raw_data", "*.csv")
    
    joined_list = glob.glob(joined_files)

    fall_26 = pd.concat(map(pd.read_csv, joined_list), ignore_index=True)
    
    #fall_26.to_csv("fall_26.csv",index=False)
    clean_csv_file = settings.get_clean_filename()

    fall_26_cleaned = clean_csv(fall_26, is_csv=False)
    fall_26_cleaned.to_csv(clean_csv_file,index=False)


def generate_rooms(filename):

    df = pd.read_csv(filename)
    unique = pd.DataFrame(df['location'].unique())

    rooms_file_csv = settings.get_rooms_filename()
    unique.to_csv(rooms_file_csv, index=False)

def ensure_clean_csvs():
    settings.load_settings_json()
    clean_csv = Path(settings.get_clean_filename())
    
    if not clean_csv.is_file():
        semester = find_current_semester()
        print(f"The {semester} Clean csv does not exist, generating new csv file")
        create_complete_semester_csv()

    rooms_file_csv = Path(settings.get_rooms_filename())
    if not rooms_file_csv.is_file():
        print("The Rooms csv does not exist, generating new csv file")
        generate_rooms(clean_csv)

    return

    