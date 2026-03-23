def is_valid_number(numbers: str) -> bool:
    try:
        int(numbers)
        return True
    except ValueError:
        return False
if __name__ == '__main__':
    while True:
        input_value_n = input("'Enter a array's length: ").strip()
        if not is_valid_number(input_value_n):
            print(f"You've entered the non-numberic value! Try again")
            continue
        n = int(input_value_n)
        input_value_arr = input("Enter a array's score: ").strip()
        print(f"Input value: {input_value_arr}")
        split_value = input_value_arr.split(', ')
        print(f"Split value: {split_value}")
        # Thử dùng map
        map_value = list(map(int, split_value))
        print(f"Map value: {map_value}")
        clean_numbers = [int(x) for x in split_value if is_valid_number(x)]
        print(f"Clean numbers: {clean_numbers}")
        if len(clean_numbers) != n:
            print(f"You've entered the wrong number of scores! Try again")
            continue
        tuple_set = tuple(clean_numbers)
        print(hash(tuple_set))
        break