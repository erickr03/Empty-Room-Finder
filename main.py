from search import available_rooms
from settings import Settings
from datetime import datetime
from print_rooms import display_rooms
from generate_csvs import ensure_clean_csvs
from time_conversions import convert_to_24Hour

days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']


def main():
    settings = Settings()
    print("Empty Classroom Finder")
    settings.load_settings_json()
    ensure_clean_csvs()
    
    while True:
        print("\n1. Settings")
        print("2. Search for empty rooms")
        print("3. Exit")
        mode  = input("Choose (1-3): ")
        print()
        
        if mode == "1":
            current_format = 12 if settings.is_time_format_12() else 24
            print(f"Current Semester is: {settings.current_semester}")
            print(f"Current time format is: {current_format}")
            # default setting is set to 24 hour format
            while True:
                try:
                    time_format = int(input("12 hour clock or 24 hour clock? (12/24) "))
                except:
                    print("Please chose 12 or 24")
                    continue

                if time_format == 24 or time_format == 12:
                    settings.change_time_format(time_format)
                    print("Changed time format to", time_format)
                    break
                else:
                    print("Please choose 12 or 24")
        # Empty Room Searching
        elif mode == "2":
            while True:
                day = input("What day would you like to see empty room: ").lower()
                if day.lower() in days:
                    break
                else:
                    print("Please chose a valid day")
            while True:
                time=""
                if settings.is_time_format_12():
                    print("12-hour search is now  available")
                    time = input("At what time (Format: 3:15 pm): ")

                    # functions in search.py search with 24 hour format
                    # the format and numbers are also validated in convert_to_24Hour()
                    time = convert_to_24Hour(time)
                    if time == -1:
                        print("Please type a valid time\n")
                        continue

                    response = available_rooms(time,day)
                    display_rooms(response)
                    break
                    
                elif not settings.is_time_format_12():
                    try:
                        time = datetime.strptime(input("At what time (Format: 15:15): "),'%H:%M').time()
                    except:
                        print("Please type a valid time\n")
                        continue
                    
                    response = available_rooms(time,day)
                    display_rooms(response)
                    break
        elif mode == "3":
            print("Shutting Down")
            break
        else:
            print("Invalid Option: ", mode)




if __name__ == "__main__":
    main()