from math import log10

n = 1234412

num = n
count = 0

while num > 0:
    count += 1
    num = num//10

print(count)

# logarithmic base 

print(int(log10(n))+1)