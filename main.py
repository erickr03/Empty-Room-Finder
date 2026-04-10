from search import search
days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']


def main():
    
    while True:
        day = input("What day would like an empty room: ").lower()
        if day in days:
            break

    time = input("At what time (Format: 3:15): ")

    search(day)






if __name__ == "__main__":
    main()