import pandas as pd
import numpy as np
from datetime import datetime


def to_time(data):
    return datetime.strptime(data,'%I:%M %p').time()

def clean_csv(data, is_csv=True):

    df = None
    if is_csv:
        df = pd.read_csv(data)
    else:
        df = data
    df= df.drop(columns=["Comments", "Info", "Title", "Credits", "Term", "Section", "Max", "Now", "Instructor", "Status","Delivery Mode"])

    # Theres lots of empty locations with just spaces
    df.replace('^\s*$',np.nan,inplace=True,regex=True) 
    df = df.dropna(subset=['Location'])

    # There was no TBAs in CS schedulings
    df['Times'] = df['Times'].replace('TBA', np.nan)
    df = df.dropna(subset=['Times'])


    # Need to access both start and end time
    df[["Start Time", "End Time"]] = df["Times"].str.split('-', expand=True)
    df["Start Time"] = df["Start Time"].str.strip()
    df["End Time"] = df["End Time"].str.strip()
    df.drop(columns=["Times"], inplace=True)


    df['Start Time Plain'] = df['Start Time'].apply(to_time)
    df['End Time Plain'] = df['End Time'].apply(to_time)

    df[["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]] = False
    df.loc[df['Days'].str.contains("M", regex=False),'Monday']= True
    df.loc[df['Days'].str.contains("T", regex=False),'Tuesday']= True
    df.loc[df['Days'].str.contains("W", regex=False),'Wednesday']= True
    df.loc[df['Days'].str.contains("R", regex=False),'Thursday']= True
    df.loc[df['Days'].str.contains("F", regex=False),'Friday']= True
    df.loc[df['Days'].str.contains("S", regex=False),'Saturday']= True


    # make search case insensitive
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    return df