user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("\nYour set:", myset)

user_input2 = input("\nEnter items for another set (space separated): ")
set2 = set(user_input2.split())
joined_set = myset.union(set2)
print("Joined set:", joined_set)