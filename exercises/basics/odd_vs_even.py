count_odd = 0
count_even = 0

for i in range(8):
    x = int(input())
    
    if x % 2 > 0:
        count_odd += x
    else:
        count_even += x

if count_odd > count_even:
    print("odd")
else:
    print("even")
    
print(count_even)
print(count_odd)