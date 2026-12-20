
import sys
import string

from .setter import format_message
from src.common import PLUGBOARD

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


def get_a_character(prompt, default):
    """This function will format the message used to configure the rotor"""

    while True:
        character = input(prompt).upper()

        if not character.strip(): # if the user enter an empty character, we consider that he wants tho enter A
            return default

        elif len(character) != 1:
            print("Enter only one character")
        
        elif character not in string.ascii_uppercase:
            print("Invalid character")

        else:
            break
    
    return character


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
            print("Wrong entry, try again")
            continue
        
        else:
            return choice
