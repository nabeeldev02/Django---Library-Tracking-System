import random

def below_ten(number):
    if number < 10:
        return number
rand_list = []
for x in range(10):
    rand_list.append(random.randint(1,20))
print(rand_list)

list_comprehension_below_10 = [x for x in rand_list if x < 10]
print(list_comprehension_below_10)

# list_comprehension_below_10 = filter(below_ten, rand_list)
# print(f"filter: {dir(list_comprehension_below_10)}")


# list_comprehension_below_10 = filter(lambda: below_ten(x) for x in rand_list, rand_list)
# print(f"filter: {dir(list_comprehension_below_10)}")