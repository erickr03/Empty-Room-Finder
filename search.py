import pandas as pd

def search(time,day):
    df= pd.read_csv("clean.csv")

    print("searching")

    result = df.loc[(df['Start Time'] == time) & (df[day] == True), ['Days', 'Location', 'Start Time', 'End Time']]

    print(result)