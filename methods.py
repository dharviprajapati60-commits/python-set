

input1 = input("Enter numbers for Set A (separate with space): ")
input2 = input("Enter numbers for Set B (separate with space): ")


set_a = set()
for num in input1.split():
    set_a.add(int(num))

set_b = set()
for num in input2.split():
    set_b.add(int(num))

print("\nSet A:", set_a)
print("Set B:", set_b)


remove = int(input("\nEnter a number to remove from Set A: "))
set_a.discard(remove)
print("Set A after removing:", set_a)


print("Common elements:", set_a.intersection(set_b))


print("Elements in Set A but not in Set B:", set_a.difference(set_b))


print("Are sets disjoint?", set_a.isdisjoint(set_b))


print("Is Set A a superset of Set B?", set_a.issuperset(set_b))