from enum import Enum
from datetime import datetime

def test_conversion():
    time  = input("Enter the time in 12 hour format (8:00 AM): ")
    convert_to_24Hour(time)
    

def convert_to_24Hour(time_string):

    hour = ""
    minute = ""
    period = ""
    class State(Enum):
        HOUR = 1
        MINUTE = 2
        PERIOD = 3

    current_state = State.HOUR

    for letter in time_string:

        if letter == ":":
            current_state = State.MINUTE
            continue
        if letter.isspace():
            current_state = State.PERIOD
            continue
        
        if current_state == State.HOUR:
            hour += letter 
        elif current_state == State.MINUTE:
            minute += letter
        elif current_state == State.PERIOD:
            period += letter

    if not valid_time(hour, minute, period):
        return -1

    twelve = f"{hour}:{minute} {period}"
    
    time_obj = datetime.strptime(twelve, "%I:%M %p")
    time_24h = time_obj.strftime("%H:%M")

    return time_24h



# validate the time
def valid_time(hour, minute, period):
    try:
        hour = int(hour)
    except:
        print("Hour must only include numbers")
        return False

    try:
        minute = int(minute)
    except:
        print("Minute must only include numbers")
        return False

    if hour < 1 or hour > 12:
        print("Hour should be in 12 hour format! 1-12")
        return False

    if minute < 0 or minute > 59:
        print("Minute should be less than 60 and greater than 0")
        return False

    period = period.lower()

    if period != "am" and period != "pm":
        print("Day period must be AM or PM")
        return False
    
    return True

