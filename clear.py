user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("\nYour set:", myset)

temp = myset.copy()
temp.clear()
print("Set after clear():", temp)