
import os
import string
import json

from src.utils import enter_character, set_string_to_list, get_a_character
from src.common import PLUGBOARD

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
    