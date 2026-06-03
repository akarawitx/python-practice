# x = int(input())

# arr = []
# for i in range(x):
#     n = int(input())
#     arr.append(n)

# # print(arr.reverase()) == none
# arr.reverse()
# print(arr)

x = int(input())
arr = list(map(int, input().split()))
arr.reverse()
# print(arr)
print(*arr) # ไม่มี []
