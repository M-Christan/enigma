
import os
import json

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
    