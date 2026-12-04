def calculate_total_distance(move_input):
    color_sequence = "roygbv"
    total_distance = 0

    for i in range(1, len(move_input)):
        current_loc = move_input[i]
        prev_loc = move_input[i - 1]

        current_ind = color_sequence.index(current_loc)
        prev_ind = color_sequence.index(prev_loc)

        if current_ind > prev_ind:
            total_distance += current_ind - prev_ind
        elif current_ind < prev_ind:
            fake_diff = prev_ind - current_ind
            actual_diff = 6 - fake_diff
            total_distance += actual_diff
        else:
            total_distance += 6

    last = move_input[-1]
    sec_last = move_input[-2]

    last_ind = color_sequence.index(last)
    seclast_ind = color_sequence.index(sec_last)

    if last_ind > seclast_ind:
        total_distance += last_ind - seclast_ind
    elif last_ind < seclast_ind:
        acc_diff = 6 - (seclast_ind - last_ind)
        total_distance += acc_diff
    else:
        total_distance += 6

    return total_distance


with open('robot_input.txt') as file:
    move_input = file.readline()
    
print(calculate_total_distance(move_input))