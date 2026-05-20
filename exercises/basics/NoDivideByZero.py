x = float(input())
y = float(input())
z = float(input())

if z != 0:
    result = (x + y) / z
    print(f"{result:.6f}")
else:
    print("cannot divide by zero")