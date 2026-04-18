user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("\nYour set:", myset)

print("\nCommon set methods:")
print("Number of items in set:", len(myset))
print("Is set empty?", not myset)
print("Copy of set:", myset.copy())
