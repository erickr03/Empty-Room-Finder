from search import search
from settings import Settings

days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']

twelve_hour = True

def main():
    settings = Settings()
    while True:
        print("1. Settings")
        print("2. Search for room")
        print("3. Exit")
        mode  = input("Choose: ")

        if mode == "1":
            while True:
                time_format = int(input("12 hour clock or 24 hour clock? (12/24) "))

                if time_format == 24 or time_format == 12:
                    settings.change_time_format(time_format)
                    break
                else:
                    print("Please choose 12 or 24")
        elif mode == "2":
            while True:
                day = input("What day would you like an empty room: ")
                if day.lower() in days:
                    break
            
            
            time=""
            if settings.twelve_hour:
                time = input("At what time (Format: 3:15 P.M): ")
            elif not settings.twelve_hour:
                time = input("At what time (Format: 15:15): ")
            

            search(time,day)
        elif mode == "3":
            break




if __name__ == "__main__":
    main()