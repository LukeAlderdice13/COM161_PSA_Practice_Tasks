def calcSumOfEvens(n):
    output = "Calculation: "
    total = 0
    for i in range(2, n + 1, 2):
        total += i
        output += str(i) + " + "
    return(output[:-3] + " = " + str(total))

def sumOfEvens():
    while True:
        num = int(input('Enter an even number: '))
        if num % 2 == 0:
            break
        print('That is not an even number. Please try again.')
    print(calcSumOfEvens(num))

def filteredAVG():
    numbers = []
    for i in range(5):
        num = float(input(f'Enter number {i + 1}: '))
        if num % 3 == 0:
            numbers.append(num)
    if len(numbers) == 0:
        print('No numbers divisible by 3 were entered.')
        return
    avg = sum(numbers) / len(numbers)

    print(f'Average: {avg}')

def main():
    filteredAVG()

main()