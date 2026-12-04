the_forest = []

with open('forest.txt', 'r') as file:
    while True:
        line = file.readline().strip()
        if line == "":
            break
        
        line_list = []
        for element in line:
            line_list.append(element)

        the_forest.append(line_list)

number_of_squares = 0

for i in range(len(the_forest)):
    for j in range(len(the_forest[i])):
        if the_forest[i][j] == '#':
            x_increment = 1
            while (j + x_increment) < len(the_forest[i]):
                if the_forest[i][j + x_increment] == '#':
                    y_increment = x_increment
                    if (i + y_increment) < len(the_forest):
                        if the_forest[i + y_increment][j] == '#' and the_forest[i + y_increment][j + x_increment] == '#':
                            number_of_squares += 1

                x_increment += 1


print(number_of_squares)
