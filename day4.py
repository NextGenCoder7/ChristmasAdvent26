barcodes = []

with open ('barcodes.txt', 'r') as file:
    for line in file:
        barcodes.append(line)

colors = ["r", "o", "y", "g", "b", "v"]


def calculate_fewest_instructions(barcode):
    if all(color == barcode[0] for color in barcode):     # ??? or rrrr for example
        return 1

    question_marks = []
    the_colors = []

    for char in barcode:
        if char == '?':
            question_marks.append(char)
        else:
            the_colors.append(char)

    if len(the_colors) == 1:    # ??v??? or b?? for example
        return 1

    if all(color == the_colors[0] for color in the_colors):    # o??oo or ??y?y?y for example
        return 1
        
    starting_min = 2

    def check_instructions(min):
        the_barcode = list(barcode)
        first_colour_index = the_barcode.index(the_colors[0])

        matches = False

        

    return check_instructions(starting_min)
