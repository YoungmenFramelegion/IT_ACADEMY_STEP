my_list_1 = [43, '22', 12, 66, 210, ["hi"]]

print(my_list_1.index(210))

my_list_1[-1].append("hello")

my_list_1.pop(2)
print(my_list_1)

my_list_2 = my_list_1.copy()
my_list_2.clear()
print(my_list_1)
print(my_list_2)