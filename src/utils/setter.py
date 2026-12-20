
import string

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
            
            elif letter.upper() in ["Û", "Ü"]:
                result += "U"

            elif letter.upper() in string.ascii_uppercase:
                result += letter.upper()
    
    return result
    

def set_string_to_list(sentence):
    """This function will put every character from a string into list"""
    result = []

    for letter in sentence:
        result.append(letter)
    
    return result


def set_character(message, plugboard):
    """This function will set the current character into his matching character in the plugboard given in parameter"""

    result = ""
    for letter in message:
        result += plugboard[letter]

    return result
