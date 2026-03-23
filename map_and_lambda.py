import sys
# Định nghĩa hàm tính số Fibonacci -> Trả về danh sách
def generate_fibonacci(n: int) -> list[int]:
    if n == 0:
        return []
    elif n == 1:
        return [0]
    else:
        sequence_fibonacci = [0, 1]
        for i in range(2, n):
            sequence_fibonacci.append(sequence_fibonacci[i - 1] + sequence_fibonacci[i - 2])
        return sequence_fibonacci

# Định nghĩa hàm lập phương các số trong dãy Fibonacci
def get_cube_fibonacci(list_number: list[int]) -> list[int]:
    cube = lambda number: number**3
    return list(map(cube, list_number))

# Định nghĩa hàm nhập liệu
def get_valid_user_input(paragraph: str) -> int:
    while True:
        try:
            valid_value_number = int(input(paragraph).strip())
            if valid_value_number < 0:
                    print(f"The number have been entered is not in the valid range")
                    continue
            return valid_value_number
        except ValueError:
            print(f"The number have been entered is not a valid number")
def main():
    try:
        count_number = get_valid_user_input("Enter a number to find fibonacci series: ")
        fibonacci_series = generate_fibonacci(count_number)
        cube_fibonacci_series = get_cube_fibonacci(fibonacci_series)
        print(f"The fibonacci series of {count_number} is: {fibonacci_series}")
        print(f"The cube of fibonacci series of {count_number} is: {cube_fibonacci_series}")
    except KeyboardInterrupt:
        sys.exit()
if __name__ == "__main__":
    main()