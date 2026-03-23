# Định nghĩa hàm xác thực đầu vào là số
def is_valid_number(numbers: str) -> bool:
    try:
        int(numbers)
        return True
    except ValueError:
        return False

if __name__ == '__main__':
    while True:
        print("Enter array's length: " )
        number = input('> ').strip()
        if not is_valid_number(number):
            print(f"You've entered the non-numberic value! Try again")
            continue
        number = int(number)
        is_valid_arr_score = filter(is_valid_number, input("\nEnter array's score: ").strip().split(', '))
        arr_score = list(map(int, is_valid_arr_score))
        if len(arr_score) != number:
            print(f"You've entered the wrong number of scores! Try again")
            continue
        max_score = max(arr_score)
        uniqued_set = set(arr_score)
        uniqued_set.remove(max_score)
        print(f"Removed max score: {max_score}")
        sorted_arr = sorted(uniqued_set)
        print(f"Sorted array: {sorted_arr}")
        runner_up_score = max(sorted_arr)
        print(f"The runner-up score is: {runner_up_score}")
        break