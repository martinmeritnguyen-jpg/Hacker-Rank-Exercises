# Định nghĩa hàm xác thực giá trị đầu vào là số
def is_valid_number(numbers: str) -> bool:
    try:
        int(numbers)
        return True
    except ValueError:
        return False

if __name__ == '__main__':
    while True:
        print('\nEnter a value for numbers x: ')
        input_value_x = input('> ').strip()
        print('\nEnter a value for numbers y: ')
        input_value_y = input('> ').strip()
        print('\nEnter a value for numbers z: ')
        input_value_z = input('> ').strip()
        print('\nEnter a value for numbers n: ')
        input_value_n = input('> ').strip()
        if not is_valid_number(input_value_x) or not is_valid_number(input_value_y) or not is_valid_number(input_value_z) or not is_valid_number(input_value_n):
            print(f"You've entered the non-numberic value! Try again")
            continue
        x = int(input_value_x)
        y = int(input_value_y)
        z = int(input_value_z)
        n = int(input_value_n)
        coordinates = [[i, j, k] for i in range(x + 1) for j in range(y + 1) for k in range(z + 1) if i + j + k != n]
        print(coordinates)
        break