from search import available_rooms
from settings import Settings
from datetime import datetime
from print_rooms import display_rooms
from generate_csvs import ensure_clean_csvs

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
                time_format = int(input("12 hour clock or 24 hour clock? (12/24) "))

                if time_format == 24 or time_format == 12:
                    settings.change_time_format(time_format)
                    print("Changed time format to", time_format)
                    break
                else:
                    print("Please choose 12 or 24")
        elif mode == "2":
            while True:
                day = input("What day would you like to see empty room: ").lower()
                if day.lower() in days:
                    break
                else:
                    print("Please chose a valid day")

            time=""
            if settings.is_time_format_12():
                print("This 12-hour search is not yet available")
                settings.change_time_format(24)
                print("Changed time format to", 24)
            elif not settings.is_time_format_12():
                time = datetime.strptime(input("At what time (Format: 15:15): "),'%H:%M').time()
                
                response = available_rooms(time,day)
                display_rooms(response)
        elif mode == "3":
            print("Shutting Down")
            break
        else:
            print("Invalid Option: ", mode)




if __name__ == "__main__":
    main()