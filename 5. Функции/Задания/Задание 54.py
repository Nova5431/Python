def sum_divisors(n):
    sum = 0
    for i in range(1, n):
        if n % i == 0:
            sum += i
    return sum


n = int(input())

for i in range(2, n + 1):
    pairs = 0
    b = sum_divisors(i)
    if i == sum_divisors(b) and b > i:
        pairs +=1
        print(f'({i}, {b})',end = '')
    elif pairs > 1:




