# Create a list
fruits = ["apple", "banana", "mango"]
print("Starting list:", fruits)

# Add item to the end of the list
fruits.append("orange")
print("After adding orange:", fruits)

# Insert item at a specific position
fruits.insert(1, "grapes")
print("After inserting grapes at position 1:", fruits)

# Remove a specific item
fruits.remove("banana")
print("After removing banana:", fruits)

# Delete item by index
del fruits[0]
print("After deleting item at index 0:", fruits)

# Edit (change) an item
fruits[0] = "pineapple"
print("After editing first item to pineapple:", fruits)

# Check length of list
print("Number of items in the list:", len(fruits))

# Loop through the list
print("Looping through the list:")
for fruit in fruits:
    print(fruit)

# Check if an item is in the list
if "mango" in fruits:
    print("Mango is in the list")
else:
    print("Mango is not in the list")

# Reverse the list
fruits.reverse()
print("Reversed list:", fruits)

# Sort the list
fruits.sort()
print("Sorted list:", fruits)

# print("First three items:", fruits[0:3])    # from index 0 to 2
# print("From second item to end:", fruits[1:]) # from index 1 to last
# print("From start to second last:", fruits[:-1]) # all except last
# print("Every second item:", fruits[::2])    # skipping by 2
# print("Reversed list using slicing:", fruits[::-1]) # reverse

# # Example 2: Numbers list
# numbers = [10, 20, 30, 40, 50]
# print("Last item:", numbers[-1])     # 50
# print("Items from third-last to end:", numbers[-3:]) # [30, 40, 50]
# print("All except last item:", numbers[:-1]) # [10, 20, 30, 40]

# # Negative indexing slicing examples

# # List of fruits
# fruits = ["apple", "banana", "mango", "orange", "grapes", "pineapple"]

# print("Original list:", fruits)

# # Slice last 3 items
# print("Last 3 items:", fruits[-3:])

# # Slice from 4th last to last (not including last)
# print("From 4th last to second last:", fruits[-4:-1])

# # Slice from second last to last
# print("Second last to last:", fruits[-2:])

# # Slice all except last 2
# print("All except last 2:", fruits[:-2])

# # Slice from 5th last to 3rd last
# print("From 5th last to 3rd last:", fruits[-5:-2])

# # Reverse list using slicing
# print("Reversed list:", fruits[::-1])

# # Every second item from end to start
# print("Every 2nd item in reverse:", fruits[::-2])