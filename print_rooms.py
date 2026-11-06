

def display_rooms(list):
    size = 10
    finished = False
    for index, item in enumerate(list):

        if finished:
            break
        print(f"{index + 1}: {item}")
        if index >size:

            while True:
                print()
                response = input("Would you like to see more rooms? (yes or no | y/n): ").lower()

                if response == "yes" or response == "y":
                    size +=10
                    break
                elif response == "no" or response == "n":
                    finished = True
                    break
                else:
                    print("Please type yes or no")