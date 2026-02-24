command = ""
car_started = False

while command != "quit":
    command = input("Type your command: ").strip().lower()

    if command == "help":
        print("Commands:")
        print('Help - Print the lists of commands')
        print('Start - Start the car')
        print('Stop - Stop the car')
        print('Quit - Quit the game')

    elif command == "start":
        if car_started:
            print("Car is already started.")
        else:
            car_started = True
            print("Car started.")

    elif command == "stop":
        if not car_started:
            print("Car is already stopped.")
        else:
            car_started = False
            print("Car stopped.")

    elif command == "quit":
        print("Quitting...")
        break

    else:
        print("Enter a valid command! Type 'help' for the list.")