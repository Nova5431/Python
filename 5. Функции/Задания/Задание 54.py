def sum_divisors(n):
    sum = 0
    for i in range(1, n):
        if n % i == 0:
            sum += i
    return sum

n = int(input())

pairs = 0

for i in range(2, n + 1):
    b = sum_divisors(i)
    if i == sum_divisors(b) and b > i:
        if pairs > 0:
            print(', ', end='')
        print(f'({i}, {b})', end='')
        pairs += 1








