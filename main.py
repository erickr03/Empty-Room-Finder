from search import search, search24
from settings import Settings
from datetime import datetime

days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']

twelve_hour = True

def main():
    settings = Settings()
    print("Empty Classroom Finder")
    while True:
        print("\n1. Settings")
        print("2. Search for room")
        print("3. Exit")
        mode  = input("Choose: ")

        if mode == "1":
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
                day = input("What day would you like an empty room: ")
                if day.lower() in days:
                    break
            
            
            time=""
            if settings.twelve_hour:
                time = input("At what time (Format: 3:15 P.M): ")
                search(time,day)
            elif not settings.twelve_hour:
                time = datetime.strptime(input("At what time (Format: 15:15): "),'%H:%M').time()
                print(time, "  in MAIN.py")
                print(type(time), "in search.py")

                search24(time,day)
            

            
        elif mode == "3":
            print("Shutting Down")
            break
        else:
            print("Invalid Option: ", mode)




if __name__ == "__main__":
    main()