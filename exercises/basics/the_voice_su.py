x,y = map(int , input().split())

countBoy = 0
countGirl = 0

for i in range(x):
    a , b , c = map(int , input().split())

    if b >= 9 or c >= 9:

        if a == 1:
            if b >= 9 and countBoy < y:
                countBoy += 1
                print(i+1, 1)
            elif c >= 9 and countGirl < y:
                countGirl += 1
                print(i+1, 2)

        
        elif a == 2:
            if c >= 9 and countGirl < y:
                countGirl += 1
                print(i+1, 2)
            elif b >= 9 and countBoy < y:
                countBoy += 1
                print(i+1, 1)



