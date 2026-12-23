def find_max(numbers):
    max_value = numbers[0]

    for i in numbers[1:]:
        if i > max_value:
            max_value = i

    return max_value

result = find_max([7, 2, 9, 4, 5])
print(result)

def main():
    result = find_max([7, 2, 9, 4, 5])
    print(result)