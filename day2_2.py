from day2_1 import calculate_total_distance

with open('robot_input.txt') as file:
    move_input = list(file.readline())

color_sequence = "roygbv"

reds = []
oranges = []
yellows = []
greens = []
blues = []
violets = []

for char in move_input:
    if char == 'r':
        reds.append(char)
    elif char == 'o':
        oranges.append(char)
    elif char == 'y':
        yellows.append(char)
    elif char == 'g':
        greens.append(char)
    elif char == 'b':
        blues.append(char)
    elif char == 'v':
        violets.append(char)

with open('new_robot_input.txt', 'w') as new_file:
    while True:
        if 'r' in move_input:
            for _ in reds:
                new_file.write('r')
                move_input.remove('r')
        elif 'v' in move_input:
            for _ in violets:
                new_file.write('v')
                move_input.remove('v')
        elif 'b' in move_input:
            for _ in blues:
                new_file.write('b')
                move_input.remove('b')
        elif 'g' in move_input:
            for _ in greens:
                new_file.write('g')
                move_input.remove('g')
        elif 'y' in move_input:
            for _ in yellows:
                new_file.write('y')
                move_input.remove('y')
        elif 'o' in move_input:
            for _ in oranges:
                new_file.write('o')
                move_input.remove('o')
            break

with open('new_robot_input.txt', 'r') as file:
    new_input = file.readline()

print(calculate_total_distance(list(new_input)))
        