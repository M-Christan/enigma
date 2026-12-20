
import string
import os
import sys
import json
import time

PLUGBOARD = {} # This dictionary will stock the plugboard using guring the execution of the program
REFLECTOR = {"A": "T", "T": "A", "B": "P", "P": "B", "C": "E", "E": "C", "D": "K", "K": "D", "F": "M", "M": "F", "G": "X", "X": "G", "H": "Y", "Y": "H", "I": "Q", "Q": "I", "J": "V", "V": "J", "L": "R", "R": "L", "N": "S", "S": "N", "O": "W", "W": "O", "U": "Z", "Z": "U"}

ROTOR1 = ['4', '10', '12', '5', '11', '6', '3', '16', '21', '25', '13', '19', '14', '22', '24', '7', '23', '20', '18','15', '0', '8', '1', '17', '2', '9']
ROTOR2 = ['0', '9', '3', '10', '18', '8', '17', '20', '23', '1', '11', '7', '22', '19', '12', '2', '16', '6', '25', '13', '15', '24', '5', '21', '14', '4']
ROTOR3 = ['1', '3', '5', '7', '9', '11', '2', '15', '17', '19', '23', '21', '25', '13', '24', '4', '8', '22', '6', '0', '10', '12', '20', '18', '16', '14']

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


def enter_choice(possible_entry):
    """This function will veify if the entry by the user is valid or not"""
    
    prompt = f"[{'/'.join(possible_entry)}] --> "

    while True:
        choice = input(prompt).strip()

        if not choice:
            print("Entry cannot be empty")
            continue

        elif len(choice) > 1 and choice.isdigit():
            print("Enter only one digits")
            continue
        
        elif choice not in possible_entry:
            print("Invalid entry")
            continue
        
        else:
            return choice


def get_a_character(prompt, default):
    """This function will format the message used to configure the rotor"""

    while True:
        character = input(prompt).upper()

        if not character.strip(): # if the user enter an empty character, we consider that he wants tho enter A
            return default

        elif len(character) != 1:
            print("Enter only one character")
        
        if character not in string.ascii_uppercase:
            print("Invalid character")

        else:
            break
    
    return character


def config_rotors(Rotors):
    """This function will set the first place of each rotors"""

    x = 1
    for rotor in Rotors:
        ask_character = get_a_character(f"Enter the first letter for the rotor {x}: ", "A")
        character_to_move = []

        for item, value in enumerate(rotor.matching_character): # To get the character before the asked one
            if item != (ord(ask_character) - 65):
                character_to_move.append(value)
        
            else:
                break
        
        for element in character_to_move: # to remove the character before te character asked
            rotor.matching_character.remove(element)
        
        rotor.matching_character.extend(character_to_move) # to move those removed character in the end of the list

        # to configure the ttt
        if rotor == Rotors[0]:
            Rotors[1].ttt -= ord(ask_character) - 65
        
        elif rotor == Rotors[1]:
            Rotors[2].ttt -= ord(ask_character) - 65

        x += 1


def display_actual_character(Rotors, Initial_position):
    """To display the current character of each rotor"""
    
    current_character = []

    i = 0
    while i < len(Rotors):
        for item, value in enumerate(Initial_position[i]):
            if value == Rotors[i].matching_character[0]:
                current_character.append(chr(item + 65))

        i += 1
    
    to_display = ""
    to_display += "        *---*---*---*\n"
    to_display += f"ROTORS: | {current_character[0]} | {current_character[1]} | {current_character[2]} |\n"
    to_display += "        *---*---*---*\n"

    return to_display


def format_message(message):
    """This function will format the message into a valid message for the program"""

    result = ""

    for letter in message.strip():

        if letter == " ": # To remove space
            continue
        
        elif not letter.isalpha(): # to remove non-literal character
            continue
        
        else:
            if letter.upper() in ["É", "È", "Ê", "Ë"]:
                result += "E"
        
            elif letter.upper() in ["À", "Â", "Ä"]:
                result += "A"
            
            elif letter.upper() in ["Ô", "Ö"]:
                result += "O"
            
            elif letter.upper() in ["Î", "Ï"]:
                result += "I"
            
            elif result.upper() in ["Û", "Ü"]:
                result += "U"

            elif letter.upper() in string.ascii_uppercase:
                result += letter.upper()
    
    return result
    

def get_message():
    """This funtion will get the message to encrypt"""

    print("Enter the message to encrypt or decrypt. Non alphabet character will be automatically transformed or removed")
    while True:
        message = input("==> ")

        if message.upper().strip() == "\\EXIT":
            print("Thanks for using this program")
            sys.exit()

        if not message.strip():
            continue
        
        else:
            break
    
    message = format_message(message)

    return message


def enter_character(letter, prompt):
    """This function gets each character for the plugboard"""
    while True:
        character = input(prompt).upper()
        once_again = False

        for alphabet in PLUGBOARD:
            if character == PLUGBOARD[alphabet]: # if the inputted character already used for a previous matching
                print("Matching already exists")
                once_again = True
        
        if once_again:
            continue

        if not character.strip(): # if the inputted character is empty, the we consider that the letter shouldn't change
            return letter

        elif not character.isalpha():
            print("Only alphabetic letters are allowed")
        
        elif len(character) != 1:
            print("Enter only one character")
        
        else:
            break
    
    return character


def set_string_to_list(sentence):
    """This function will put every character from a string into list"""
    result = []

    for letter in sentence:
        result.append(letter)
    
    return result


def config_plubgoard():
    """Here is the mais function to configure the plugboard"""

    #os.system("cls" if os.name=="nt" else "clear")
    print("\nLet's configure the plugboard before starting it")
    print("Let the prompt empty or enter the same letter if you don't want to swap the letter")

    alphabet = string.ascii_uppercase # This variable will stock all the character used
    alphabet = set_string_to_list(alphabet)

    matched_letter = [] # this list will stock the character already used to avoid the duplication
    for letter in alphabet:
        if letter in matched_letter:
            continue
        
        else:
            matching_letter = enter_character(letter, f"{letter} > ")
            PLUGBOARD[letter] = matching_letter # To put the matching character into the plugboard
            PLUGBOARD[matching_letter] = letter
            matched_letter.append(matching_letter) # The inputter character will be stocketd into a variable 

    with open("src/common/config.json", "w") as file: # The result will be stocked into a permanent file and can be used again for the next execution
        json.dump(PLUGBOARD, file)

    return PLUGBOARD


def set_character(message, plugboard):
    """This function will set the current character into his matching character in the plugboard given in parameter"""

    result = ""
    for letter in message:
        result += plugboard[letter]

    return result


def get_actual_character(Rotors, Initial_position):
    """To display the current character of each rotor"""
    
    current_character = []

    i = 0
    while i < len(Rotors):
        for item, value in enumerate(Initial_position[i]):
            if value == Rotors[i].matching_character[0]:
                current_character.append(chr(item + 65))

        i += 1
    
    to_return = ""
    to_return += "        *---*---*---*\n"
    to_return += f"ROTORS: | {current_character[0]} | {current_character[1]} | {current_character[2]} |\n"
    to_return += "        *---*---*---*\n"

    return to_return


def check_configuration():
    """This function will verify if it's necessary to ask for a new plugboard"""

    ask_for_new_plugboard = False

    if os.path.exists("src/common/config.json"): # To verify if a configuration file exists and correctly configured
        with open("src/common/config.json", "r") as file:
            try:
                saved_plugboard = json.load(file)
            
            except Exception: # if the configuration file is empty
                ask_for_new_plugboard = True
                saved_plugboard = {}
        
        if len(saved_plugboard) == 26: # if the configuration file is not configured correctly
            for character in saved_plugboard:
                if len(character) != 1 or len(saved_plugboard[character]) != 1:
                    ask_for_new_plugboard = True
    
        else:
            ask_for_new_plugboard = True

    else:
        ask_for_new_plugboard = True
        
    return (False, saved_plugboard) if ask_for_new_plugboard == False else (True, {})


def turn_rotors(ROTORS):
    """This function will turn every rotors in one times"""

    for rotor in ROTORS:
        rotor.turn()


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


def main():
    """This is the main function of this program"""

    while True:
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
