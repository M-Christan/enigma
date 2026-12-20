
import string
import os
import sys
import json
import time

from src.common import PLUGBOARD, REFLECTOR, ROTOR1, ROTOR2, ROTOR3
from src.utils import set_character, save_file, get_actual_character, config_plubgoard, config_rotors, check_configuration, get_message, enter_choice


class Rotors:

    def __init__(self, ttt, matching_character): # ttt : time to turn
        self.ttt = ttt
        self.init_ttt = ttt
        self.matching_character = matching_character

    def turn(self):
        self.ttt -= 1

        if self.ttt == 0:
            to_remove = self.matching_character.pop(0)
            self.matching_character.append(to_remove)
            self.ttt = self.init_ttt


def rotors_passage(message, ROTORS):
    """This function will use the rotor to change each character"""

    result = []
    final_result = ""

    for letter in message:
        turn_rotors(ROTORS)

        x = ROTORS[0].matching_character[ord(letter) - 65] # pass the letter to the first rotor

        y = ROTORS[1].matching_character[int(x)] # pass the letter from the first rotor to the second letter

        z = ROTORS[2].matching_character[int(y)] # pass the letter from the second rotor to the third rotor

        reflected_letter = ord(REFLECTOR[chr(int(z) + 65)]) - 65 # pass the letter from the third rotor to the reflector

        a = 0
        for item, value in enumerate(ROTORS[2].matching_character): # this loop repasses the the letter from the refletor to the third rotor
            if int(value) == reflected_letter:
                a = item

        b = 0
        for item, value in enumerate(ROTORS[1].matching_character): # this loop repasses the the letter from the third rotor to the second rotor
            if int(value) == a:
                b = item
        
        c = 0 
        for item, value in enumerate(ROTORS[0].matching_character): # this loop repasses the the letter from the second rotor to the first rotor
            if int(value) == b:
                c = item

        result.append(c) # to add the result from the rotors to a list

    for value in result: # This loop will change the number to a litterals character
        final_result += chr(value + 65)

    return final_result


def turn_rotors(ROTORS):
    """This function will turn every rotors in one times"""

    for rotor in ROTORS:
        rotor.turn()


def main():
    """This is the main function of this program"""

    while True:
        os.system("cls" if os.name == "nt" else "clear")

        R1 = Rotors(1, list(ROTOR1))
        R2 = Rotors(26, list(ROTOR2))
        R3 = Rotors(676, list(ROTOR3))

        ask_configuration = check_configuration()

        if ask_configuration[0]: # If the configuration file doesn't exist or not configured correctly
            PLUGBOARD = config_plubgoard()

        else: # If the configuration file is configured correctly, the user will be asked if he want to used the existed configuration or configure a new one
            print("Do you want to configure a new plugboard or use the saved one")
            print("1) Configure a new one")
            print("2) Use the plugboard already saved")
            print("3) Exit")
            choice = enter_choice(["1", "2", "3"])

            if choice == "1":
                PLUGBOARD = config_plubgoard()

            elif choice == "2":
                PLUGBOARD = ask_configuration[1]

            else:
                print("Thanks for using this program")
                sys.exit()  

        config_rotors([R1, R2, R3])

        os.system("cls" if os.name=="nt" else "clear")
        print("=== WELL DONE ===")

        while True:
            rotors_position = get_actual_character([R1, R2, R3], [list(ROTOR1), list(ROTOR2), list(ROTOR3)])
            print("\n" + rotors_position)

            message = get_message()
            plugged_message = set_character(message, PLUGBOARD)

            after_rotor = rotors_passage(plugged_message, [R1, R2, R3])

            final_result = set_character(after_rotor, PLUGBOARD)
            print(f"\nResult: {final_result}")
            print()

            save_file(message, final_result, PLUGBOARD, rotors_position)

            print("\nWhat's next")
            print("1) Continue")
            print("2) Reconfigure")
            print("3) Exit")
            next_choice = enter_choice(["1", "2", "3"])

            if next_choice == "1":
                pass

            elif next_choice == "2":
                os.system("cls" if os.name == "nt" else "clear")
                break
            
            else:
                print("Thanks for using this program")
                sys.exit()


if __name__ == "__main__":
    """Main program"""

    try:
        main()
    
    except KeyboardInterrupt:
        print("Thanks for using this program")
        sys.exit()
    
    except Exception as e:
        print(f"An error occured: {e}")
