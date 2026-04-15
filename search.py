import pandas as pd
from datetime import datetime

def search(time,day):
    df= pd.read_csv("clean.csv")

    print("searching")

    result = df.loc[(df['Start Time'] == time) & (df[day] == True), ['Days', 'Location', 'Start Time', 'End Time']]

    print(result)

def search24(time,day):
    df= pd.read_csv("clean.csv")

    print("searching")
    df["Start Time Plain"] = pd.to_datetime(df["Start Time Plain"])
    df["End Time Plain"] = pd.to_datetime(df["End Time Plain"])

    time = pd.to_datetime(f"2026-04-14 {time}")
    
    result = df.loc[
        (
            (df['Start Time Plain'] > time) | (df['End Time Plain'] < time) ) & 
            (df[day]), 
            ['Days', 'Location', 'Start Time', 'End Time']
    ]

    print(result)

    

