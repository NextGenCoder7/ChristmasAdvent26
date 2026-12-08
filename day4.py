from copy import deepcopy
import random

barcodes = []

with open ('barcodes.txt', 'r') as file:
    for line in file:
        barcodes.append(line)

all_colours = ["r", "o", "y", "g", "b", "v"]


def calculate_fewest_instructions(barcode):
    if all(colour == barcode[0] for colour in barcode):     # ??? or rrrr for example
        return 1

    question_marks = []
    barcode_colours = []

    for char in barcode:
        if char == '?':
            question_marks.append(char)
        else:
            barcode_colours.append(char)

    if len(barcode_colours) == 1:    # ??v??? or b?? for example
        return 1

    if all(color == barcode_colours[0] for color in barcode_colours):    # o??oo or ??y?y?y for example
        return 1

    all_possible_combos = []
    def get_all_possible_combinations(length):
        return all_possible_combos

    def check_instructions(length):
        # first_colour_index = the_barcode.index(barcode_colours[0])
        # other_colours = deepcopy(all_colours)
        # other_colours.remove(barcode_colours[0])

        instruction = ""
        simulated_barcode = ""

        possible_combos = get_all_possible_combinations(length)      # ??????v for example, v is on index 6 and is the first colour   
        while len(possible_combos > 0):
            instruction = random.choice(possible_combos)
            simulated_barcode += [instruction[counter % length] for counter in range(len(barcode))]
            
            correspondings = zip(list(barcode), list(simulated_barcode))
            matched = True
            for tuple_element in correspondings:
                if tuple_element[0] != '?' and tuple_element[0] != tuple_element[1]:
                    possible_combos.remove(instruction)
                    matched = False
                    break

            if matched:
                return length

        length += 1
        check_instructions(length)
                    
    starting_length = 2
    return check_instructions(starting_length)
