# Định nghĩa hàm xác định tính hợp lệ của giá trị đầu vào
def is_valid_number(year: str) -> bool:
    try:
        int(year)
        return True
    except ValueError:
        return False

# Định nghĩa hàm xác định năm nhuận
def is_leap(year: int) -> bool:
    if year % 4 != 0 or (year % 100 == 0  and year % 400 != 0):
        return False
    return True

if __name__ == '__main__':
    while True:
        print('\nEnter a value year: ')
        enter_value_year = input('> ').strip()
        if not is_valid_number(enter_value_year):
            print(f"You've entered the non-numberic value! Try again")
            continue
        year = int(enter_value_year)
        defined_leap_year = is_leap(year)
        if defined_leap_year:
            print(f"{year} is a leap year")
        else:
            print(f"{year} is not a leap year")
        break