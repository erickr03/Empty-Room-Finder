from search import search, classes_at_time_24_format, available_rooms
from settings import Settings
from datetime import datetime

days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']

twelve_hour = True

def main():
    settings = Settings()
    settings.load_settings_json()

    print("Empty Classroom Finder")
    while True:
        print("\n1. Settings")
        print("2. Search unavailable classes")
        print("3. Search for empty rooms")
        print("4. Exit")
        mode  = input("Choose: ")
        print()
        
        if mode == "1":
            current_format = 12 if settings.is_time_format_12() else 24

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
                day = input("What day would you like to see unavailable classes: ").lower()
                if day.lower() in days:
                    break
                else:
                    print("Please chose a valid day")
            
            
            time=""
            if settings.is_time_format_12():
                time = input("At what time (Format: 3:15 P.M): ")
                search(time,day)
            elif not settings.is_time_format_12():
                time = datetime.strptime(input("At what time (Format: 15:15): "),'%H:%M').time()
                
                response = classes_at_time_24_format(time,day)
                print(response)

        elif mode == "3":
            while True:
                day = input("What day would you like to see empty room: ").lower()
                if day.lower() in days:
                    break
                else:
                    print("Please chose a valid day")

            time=""
            if settings.is_time_format_12():
                print("This format search is not yet available")
            elif not settings.is_time_format_12():
                time = datetime.strptime(input("At what time (Format: 15:15): "),'%H:%M').time()
                
                response = available_rooms(time,day)
                print(response)
        elif mode == "4":
            print("Shutting Down")
            break
        else:
            print("Invalid Option: ", mode)




if __name__ == "__main__":
    main()