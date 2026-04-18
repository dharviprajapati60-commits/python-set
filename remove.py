user_input = input("Enter items for your set (space separated): ")
myset = set(user_input.split())
print("Original set:", myset)

remove_item = input("\nEnter an item to remove from the set: ")
myset.discard(remove_item) 
print("Set after removing:", myset)