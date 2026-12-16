# part 1
# barcodes = []

# with open ('barcodes.txt', 'r') as file:
#     for line in file:
#         barcodes.append(line.strip())

# part 2
barcode = ""
with open('barcodes.txt', 'r') as file:
    for line in file:
        barcode += line.strip()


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

    length = len(set(barcode_colours))

    def check_instructions(length):
        required_colors_and_pos = {}

        conflict = True
        while conflict:
            conflict = False
            for index, char in enumerate(barcode):
                if char == "?":
                    continue
                
                instruction_index = index % length
                if instruction_index not in required_colors_and_pos:
                    required_colors_and_pos.update({instruction_index: char})
                else:
                    if char != required_colors_and_pos[instruction_index]:
                        conflict = True
                        break

            if conflict:
                length += 1
                required_colors_and_pos = {}

        return length

    return check_instructions(length)

# part 1
# instructions = 0

# for barcode in barcodes:
#     length = calculate_fewest_instructions(barcode)
#     instructions += length

# print(instructions)

# part 2
length = calculate_fewest_instructions(barcode)
print(length)