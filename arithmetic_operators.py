# Định nghĩa hàm tính tổng 2 số hạng
def add_operator(a: int, b: int) -> int:
    return a + b

# Định nghĩa hàm tính hiệu của 2 số hạng:
def subtraction_operator(a: int, b: int) -> int:
    return a - b

# Định nghĩa hàm tính tích của 2 số hạng:
def multiple_operator(a: int, b: int) -> int:
    return a * b
# Định nghĩa hàm kiểm tra tính hợp lệ của dữ liệu
# Dùng chuyển kiểu dữ liệu thành float()
# -> vì có bao hàm số nguyên và số thực
def is_valid_number(a: str, b: str) -> bool:
    try: 
        float(a)
        float(b)
        return True
    except ValueError:
        return False
    

if __name__ == '__main__':
    
    while True:
        print('Please enter value for number a: ')
        input_value_a = input('> ').strip()
        print('Please enter value for number b: ')
        input_value_b = input('> ').strip()
        if not is_valid_number(input_value_a, input_value_b):
            print(f"You've entered a non-numberic of two variables {input_value_a} and {input_value_b}! Try again!")
            continue
        a = float(input_value_a)
        b = float(input_value_b)
        add_result = add_operator(a, b)
        subtraction_result = subtraction_operator(a, b)
        multiple_result = multiple_operator(a, b)
        print(f"The result of add operator of 2 numbers {a} and {b}: {add_result}")
        print(f"The result of subtraction operator of 2 numbers {a} and {b}: {subtraction_result}")
        print(f"The result of multiple operator of 2 numbers {a} and {b}: {multiple_result}")
        break