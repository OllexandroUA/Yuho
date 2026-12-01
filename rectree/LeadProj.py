from tree import BST
from random import randint

mine_tree = BST()
data = [randint(1, 100) for _ in range(20)]
for value in data:
    mine_tree.insert(value)

mine_tree.print_inorder()
print(mine_tree.find(54))










# def clean(rooms):
#     if not rooms:
#         print("All rooms clean")
#         return
#     print(f"Now cleaning {rooms[0]}")
#     clean(rooms[1:])
# home_rooms = ["Bedroom", "Kitchen", "Living room", "Bathroom", "Dining room"]
# clean(home_rooms)