# 1-misol
my_tuple = ("a", "b", "c", "d")
new_tuple = ()

for i in range(len(my_tuple)):
    new_tuple += ((i, my_tuple[i]), )

print(new_tuple)

# 2-misol
my_tuple = ("apple", "banana", "ok")
new_tuple = tuple(word[::-1] for word in my_tuple)
print(new_tuple)

# 3-misol
my_dict = {"a": "1", "b": "2"}
new_dict = {value: key for key, value in my_dict.items()}
print(new_dict)

# 4-misol
animals = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}

hayvon = input("Hayvon nomini kiriting: ")

if hayvon in animals:
    print(animals[hayvon])
else:
    print("Bunday hayvon bazada yo'q")

# 5-misol
numbers = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(numbers)

# 6-misol
text = "salom"
result = [ch * 2 for ch in text]
print(result)
