
import os
import time

from .getter import enter_choice

def save_file(message, result, plugboard, rotors_position):
    """The users can save the encrypted message to a file"""

    print("Would you want to save the result to a file")
    print("1) Yes")
    print("2) No")

    choice = enter_choice(["1", "2"])

    format_plugboard = []
    for key in plugboard:
        format_plugboard.append(key + f": {plugboard[key]}")

    if choice == "1":
        if not os.path.exists("Backup"):
            os.mkdir("Backup")
        filename = f"Backup/saved_file_{time.strftime('%d-%m-%y_%H-%M-%S')}.txt"

        final_plugboard = ", ".join(format_plugboard)

        with open(filename, "w") as file:
            file.write("PLUGBOARD: " + final_plugboard + "\n")
            file.write(rotors_position + "\n")
            file.write("Entered message: " + message + "\n")
            file.write(f"Result: {result}")

        print(f"File saved correctly in: {filename}")
    
    else:
        pass
        