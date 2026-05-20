x,y,z = map(int , input().split())

if z == 1:
    print(x+y)
elif z == 2:
    print(x-y)
elif z == 3:
    print(x*y)
elif z == 4:
    if y != 0:
        print(x//y)
    else:
        print("cannot divide by zero")
elif z == 5:
    if y != 0:
        print(x%y)
    else:
        print("cannot divide by zero")