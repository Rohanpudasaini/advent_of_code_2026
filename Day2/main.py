def calculate_steps(message: str, code: str) -> int:
    code_index, message_index, total_steps, step = 0, 1, 0, 0
    while code_index < len(code):
        if message_index >= 6:
            message_index = 0
        if message[message_index] == code[code_index]:
            message_index += 1
            code_index += 1
            total_steps += step
            step = 0
        else:
            message_index += 1
        step += 1

    return total_steps + 1


with open("Day2/input.txt", "r") as file:
    code = file.read()

    print(calculate_steps("roygbv", code))
