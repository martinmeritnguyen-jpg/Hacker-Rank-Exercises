# Định nghĩa hàm xác thực giá trị đầu vào là số
def is_valid_number(numbers: str) -> bool:
    try:
        int(numbers)
        return True 
    except ValueError:
        return False

if __name__ == '__main__':
    while True:
        print('\nEnter a value number: ')
        input_value_numbers = input('> ').strip()
        if not is_valid_number(input_value_numbers):
            print(f"You've entered the non-numberic value! Try again")
            continue
        numbers = int(input_value_numbers)
        for number in range(1, numbers + 1):
            print(number, end='')
        break
