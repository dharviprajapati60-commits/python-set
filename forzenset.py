user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("\nYour set:", myset)

frozen = frozenset(myset)
print("Frozenset version of your set:", frozen)