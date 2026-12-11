my_set = {1, 2, 3, 4, 5}
print(f"Length of a set is {len(my_set)}")
print(f"Maximum value in a set is {max(my_set)}")
print(f"Minimum value in a set is {min(my_set)}")
print(f"Sum of all values in a set is {sum(my_set)}")


print(f"Adding an element to a set: {my_set.add(6)}")
print(f"Set after adding an element: {my_set}")

print(f"Removing an element from a set: {my_set.remove(3)}")
print(f"Set after removing an element: {my_set}")

print(f"Discarding an element from a set: {my_set.discard(10)}") #Raises no error if the element is not found
print(f"Set after discarding an element: {my_set}")

print(f"Popping an element from a set: {my_set.pop()}") #Removes and returns an arbitrary element from the set
print(f"Set after popping an element: {my_set}")

print(f"Clearing all elements from a set: {my_set.clear()}") #Removes all elements from the set
print(f"Set after clearing all elements: {my_set}")

print(f"Copying a set: {my_set.copy()}")

print(f"Updating a set with another set: {my_set.update({7, 8, 9})}")
print(f"Set after updating: {my_set}")

print(f"Sorted values in a set are {sorted(my_set)}")