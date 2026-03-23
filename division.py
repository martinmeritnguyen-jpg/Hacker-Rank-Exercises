# Định nghĩa hàm xác thực dữ liệu đầu vào có phải số
def is_valid_number(a: str, b: str) -> bool:
    try:
        float(a)
        float(b)
        return True
    except ValueError:
        return False

# Định nghĩa hàm tính thương của 2 số hạng a, b
def division_operator(a: int, b: int) -> float:
    return a / b

# Định nghĩa hàm tính thương lấy nguyên của 2 số hạng a, b
def integer_division_operator(a: int, b: int) -> int:
    return a // b

if __name__ == '__main__':
    while True:
        print('Enter value for number a: ')
        input_value_a = input('> ').strip()
        print('Enter value for number b: ')
        input_value_b = input('> ').strip()
        if not is_valid_number(input_value_a, input_value_b):
            print(f"You've entered a non-numberic of two variables {input_value_a} and {input_value_b}! Try again!")
            continue
        a = float(input_value_a)
        b = float(input_value_b)
        division_result = division_operator(a, b)
        integer_division_result = int(integer_division_operator(a, b))
        print(f"The result of integer division operator of 2 numbers {a} and {b}: {integer_division_result}")
        print(f"The result of division operator of 2 numbers {a} and {b}: {division_result}")
        
        break