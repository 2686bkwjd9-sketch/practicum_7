n, k, r = map(float, input().split())
l = n
day = 1
while l < r:
    l += l*(k/100)
    day += 1
print(day)
