barcodes = []

with open ('barcodes.txt', 'r') as file:
    for line in file:
        barcodes.append(line.strip())


def calculate_fewest_instructions(barcode):
    if all(colour == barcode[0] for colour in barcode):     # ??? or rrrr for example
        return 1

    barcode_colours = []

    for char in barcode:
        if char != '?':
            barcode_colours.append(char)

    if len(barcode_colours) == 1:    # ??v??? or b?? for example
        return 1

    if all(color == barcode_colours[0] for color in barcode_colours):    # o??oo or ??y?y?y for example
        return 1

    def check_instructions():
        instruction = ""
        simulated_barcode = ""     

        required_colors_and_pos = {} 

        for char in (barcode_colours):
            required_colors_and_pos.setdefault(char)

        length = len(set(barcode_colours))
        
        for index, char in enumerate(barcode[:length]):
            if char != '?':
                required_colors_and_pos.update({f"{char}": index})

        possible_combos = get_all_possible_combinations(length, required_colors_and_pos)   
       
    return check_instructions()


# instruction = random.choice(possible_combos)
#             simulated_barcode += [instruction[counter % length] for counter in range(len(barcode))]
            
#             correspondings = zip(list(barcode), list(simulated_barcode))
#             matched = True
#             for tuple_element in correspondings:
#                 if tuple_element[0] != '?' and tuple_element[0] != tuple_element[1]:
#                     possible_combos.remove(instruction)