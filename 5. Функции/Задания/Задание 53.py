def is_palindrome(n):
    very_old_n = n
    num = 0

    while n > 0:
        num = num * 10 + n % 10
        n = n // 10
    return very_old_n == num
c = 0
a = int(input())
b = int(input())
for num in range(a, b+1):
    if is_palindrome(num):
        print(num, end=' ')
        c += 1
if c == 0:
    print('Нет палиндромов')





    






