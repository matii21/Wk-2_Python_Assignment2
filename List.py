# Question 1: Create an empty list called my_list.
my_list = []
print("Question 1 - Empty list created:", my_list)

# Question 2: Append the following elements to my_list: 10, 20, 30, 40.
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("Question 2 - After appending 10, 20, 30, 40:", my_list)

# Question 3: Insert the value 15 at the second position in the list.
my_list.insert(1, 15)
print("Question 3 - After inserting 15 at position 2:", my_list)

# Question 4: Extend my_list with another list: [50, 60, 70].
my_list.extend([50, 60, 70])
print("Question 4 - After extending with [50, 60, 70]:", my_list)

# Question 5: Remove the last element from my_list.
removed_element = my_list.pop()
print("Question 5 - After removing the last element (which was", removed_element, "):", my_list)

# Question 6: Sort my_list in ascending order.
my_list.sort()
print("Question 6 - After sorting in ascending order:", my_list)

# Question 7: Find and print the index of the value 30 in my_list.
index_of_30 = my_list.index(30)
print("Question 7 - Index of value 30:", index_of_30)
