n = float(input())
k = 0
n2 = float(input())
while n2!=0:
    if n>n2:
        k+=1
    n=n2
    n2=float(input())
print(k)
