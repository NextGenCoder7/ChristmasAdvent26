from collections import deque

buttons = []

with open('microwave_buttons.txt', 'r') as file:
    for line in file:
        buttons.append(line.strip())


def apply_button(working_num, button):

    def oct_representation(working_num):
        remainders_list = []
        
        quotient = working_num // 8
        while quotient != 0:
            remainder = working_num % 8
            remainders_list.append(remainder)
            working_num = quotient
            quotient = working_num // 8

        remainder = working_num % 8
        remainders_list.append(remainder)
        
        remainders_list.reverse()
        num = ""
        for digit in remainders_list:
            num = num + str(digit)

        return int(num)

    if len(button) == 1:
        if working_num == 0:
            working_num = int(button)
        else:
            new_num = str(working_num) + str(button)
            working_num = int(new_num)
    elif button == '*8':
        working_num = working_num * 8
    elif button == '*9':
        working_num = working_num * 9
    elif button == '/2':
        working_num = working_num // 2
    elif button == 'bksp':
        if working_num < 10:
            working_num = 0
        else:
            num = str(working_num)
            new_num = num[:-1]
            working_num = int(new_num)
    elif button == '1->9' or button == '0->9':
        num = str(working_num)
        new_num = ""
        for digit in num:
            if digit == button[0]:
                new_num = new_num + '9'
            else:
                new_num = new_num + digit
        working_num = int(new_num)
    elif button == 'oct':
        working_num = oct_representation(working_num)

    return working_num


generated_nums = set()
working_num = 0

# part 1
# for i in range(len(buttons)):
#     for j in range(len(buttons)):
#         for k in range(len(buttons)):
#             working_num = apply_button(working_num, buttons[i])
#             working_num = apply_button(working_num, buttons[j])
#             working_num = apply_button(working_num, buttons[k])
#             generated_nums.add(working_num)
#             working_num = 0

# part 2
generated_nums.add(0)
queue = deque([0])

while queue:
    working_num = queue.popleft()

    for button in buttons:
        new_num = apply_button(working_num, button)

        if new_num <= 9999 and new_num not in generated_nums:
            generated_nums.add(new_num)
            queue.append(new_num)

total = 0
for number in generated_nums:
    total += number

print(total)

