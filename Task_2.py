def readFile(fileName):
    file = open(fileName, 'r')
    lines = file.readlines()
    file.close()
    stripped_lines = []
    for line in lines:
        line = line.strip()
        stripped_lines.append(line)
    return stripped_lines


def average(lines):
    total = 0
    for line in lines:
        split_line = line.split(',')
        total += int(split_line[1])
    return total / len(lines)

def percentages(lines):
    colours = []
    percentages = []
    for line in lines:
        split_line = line.split(',')
        colour = split_line[0]
        if colour not in [c[0] for c in colours]:
            colours.append((colour, 1))
        else:
            index = [c[0] for c in colours].index(colour)
            colours[index] = (colour, colours[index][1] + 1)
    for colour in colours:
        percentage = (colour[1] / len(lines)) * 100
        percentages.append(f"{colour[0]}: {percentage:.1f}%")
    return percentages


def main():
    filepath = 'optometry.txt'
    lines = readFile(filepath)
    avg = average(lines)
    print(f"Average Age: {avg}")
    percentages_list = percentages(lines)
    for percentage in percentages_list:
        print(percentage)
        
main()