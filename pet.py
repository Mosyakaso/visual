def parse_input():
    print("Введите числа:")
    input_str = input().strip()
    
    numbers = []
    for item in input_str.split():
        try:
            num = int(item)
            numbers.append(num)
        except ValueError:
            print(f"Ошибка: '{item}' не является целым числом.")
            return None
    
    return numbers

def find_unique_numbers(numbers):
    
    if not numbers:
        return []
    
    sorted_numbers = sorted(numbers)
    
    unique_numbers = []
    prev_num = sorted_numbers[0]
    unique_numbers.append(prev_num)
    
    for i in range(1, len(sorted_numbers)):
        current_num = sorted_numbers[i]
        if current_num != prev_num:
            unique_numbers.append(current_num)
            prev_num = current_num
    
    return unique_numbers

def main():
    
    numbers = parse_input()
    
    if numbers is None:
        return
    
    unique_nums = find_unique_numbers(numbers)
    print("Вывод:")
    print(*unique_nums)

if __name__ == "__main__":
    main()