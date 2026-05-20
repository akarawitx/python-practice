n = int(input())

vans = [0 , 0 , 0]

for i in range(n):
    
    t = int(input())

    index = 0

    # หาคันที่ว่าง
    for j in range(len(vans)):
        if vans[j] < vans[index]:
            index = j

    if index == 0:
        print("A")
    elif index == 1:
        print("B")
    elif index == 2:
        print("C")

    vans[index] += t
