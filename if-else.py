# Cho số nguyên 
# Kiểm tra xem số nguyên đó là số chẵn hay số lẻ
# Nếu là số lẻ -> In ra Weird
# Nếu là số chẵn + thuộc [2, 5] -> In ra Not Weird
# Nếu là số chẵn + thuộc [6, 20] -> In ra Weird
# Nếu là số chẵn + > 20 -> In ra Not Weird
# Ràng buộc: 1 <= n <= 100

# Cho số nguyên
number = 20
def validate_number(number: int) -> str:
    if number % 2 == 0:
        if number in range(2, 6):
            return 'Not Weird'
        elif number in range(6, 21):
            return 'Weird'
        elif number > 20:
            return 'Not Weird'
    else:
        return 'Weird'

if __name__ == '__main__':
    try:
        print('Enter your number: ')
        input_value = int(input('> ').strip())
        is_valid_number = validate_number(input_value)
        print(f"You've entered {input_value}: {is_valid_number}")
    except ValueError:
        raise(f"You've entered non-number value: {input_value}! Try again!")
