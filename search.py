import pandas as pd
from datetime import datetime
from settings import Settings

settings = Settings()
settings.load_settings_json()

def classes_at_time_24_format(time,day):
    semester_clean_file = settings.get_clean_filename()
    df= pd.read_csv(semester_clean_file)

    # all columns are strings, must change to time object

    # only the time is the data needed
    df["start_time_plain"] = pd.to_datetime(df["start_time_plain"],format="%H:%M:%S")
    df["end_time_plain"] = pd.to_datetime(df["end_time_plain"],format="%H:%M:%S")
    df["start_time_plain"] = df["start_time_plain"].dt.time
    df["end_time_plain"] = df["end_time_plain"].dt.time
    
    time = pd.to_datetime(f"{time}").time()
    
    result = df.loc[
        (
            # return classes that are ongoing at inputted hour 
            ((df['start_time_plain'] <= time) & (time <= df['end_time_plain'])) ) & (df[day]), 
            ['course','days', 'location', 'start_time', 'end_time']
    ]
    return result

    
def available_rooms(time,day):
    rooms_file_csv = settings.get_rooms_filename()
    df_rooms = pd.read_csv(rooms_file_csv)
    all_rooms = df_rooms['0']

    # Rooms that are in use at inputted time
    classes_occupied = classes_at_time_24_format(time,day)
    unavailable_rooms = classes_occupied['location']

    # rooms not in use
    available_rooms = all_rooms[~all_rooms.isin(unavailable_rooms)].to_list()
    #available_rooms = pd.DataFrame(available_rooms)
   
    return available_rooms
