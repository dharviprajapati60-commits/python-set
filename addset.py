user=input("enter items to your set=")
myset=set(user.split())
print("original set=",myset)

new_item=input("enter items to add your set=")
myset.add(new_item)
print("set after adding=",myset)