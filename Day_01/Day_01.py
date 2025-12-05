with open('Day_01.txt', 'r') as input:
    lines = [line.strip() for line in input.readlines()]

position = 50
zero_count = 0
cross_zero_count = 0

for line in lines:
    direction = line[0]
    number = int(line[1:])

    # Track crossings, but reduce all numbers to two digits
    cross_zero_count += number // 100
    number = number % 100

    sign = {'L': -1, 'R': 1}
    rotation = sign[direction] * number

    start_pos = position

    position += rotation
    # start is always 0-99. Crossing 0 or 100 means a zero.
    # Don't count 100 here because captured at zero check later
    # abs(number) ensures 'L0' or similar not counted
    # This check would also catch any left from zero, so exclude those
    if (position > 100 or position <0) and abs(number) > 0 and start_pos != 0:
        cross_zero_count += 1

    # Increment both counters for ending at zero
    position = position % 100
    if position == 0:
        zero_count += 1
        cross_zero_count += 1

print(f'Part 1 answer: {zero_count}')
print(f'Part 2 answer: {cross_zero_count}')