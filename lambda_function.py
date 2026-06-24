# def double (x):
#     return x * 2
# arr = [6.7, 8.9, 3.4, 23.4567, 9.765]
# new_arr = list(map(lambda x: x*2, arr))
# print(new_arr)


# arr1 = ["hallo", "apple", "sixseven", "nothing"]
# new_arr = list(map(lambda x: len(x), arr1))
# print(new_arr)


arr = [-6, 8, 9, 0, -45, 34, 78, 32, -15]
arr.sort(key=lambda x: abs(x))
print(arr)