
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
