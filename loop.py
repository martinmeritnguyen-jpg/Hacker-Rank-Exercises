# Định nghĩa hàm xác thực giá trị đầu vào có phải kiểu số
def is_valid_number(numbers: str) -> bool:
    try:
        int(numbers)
        return True
    except ValueError:
        return False

numbers = 5

if __name__ == '__main__':
    while True:
        print('Enter your number: ')
        input_value_number = input('> ').strip()
        if not is_valid_number(input_value_number):
            print('The value have been entered is non-numberic! Try again')
            continue
        break
