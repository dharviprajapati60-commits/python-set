user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("Original set:", myset)

print("\nLooping through the set:")
for item in myset:
    print(item)