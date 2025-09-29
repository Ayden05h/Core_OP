# Remove Duplicates (Keep Order)
# Return the values in the order they first appeared, without duplicates.
# Input: ["apple", "banana", "apple", "kiwi", "banana"]
# Output: ["apple", "banana", "kiwi"]

def remove_duplicates(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)  # fixed variable name
    return result


# Test
print(remove_duplicates(["apple", "banana", "apple", "kiwi", "banana"]))
# Expected: ["apple", "banana", "kiwi"]

#FOr this problem I chose to use a set to track seen items because of its O(1) average time complexity for lookups and insertions.
#The set quickly checked if an item had been seen before, and the list preserved the order of first appearances.
#this worked due to set lookups and insertions being O(1) on average, making the overall complexity O(n).
#The 30 minute time limit made my decision one that would work quick. I went for something straight forward instead of expirementing with something that could have taken more time. 
#a trade off I accepted was the two data structures, this allowed more memory usage and benefits towards effeciency. 
#Overall, this approach efficiently removes duplicates while maintaining the original order of items. The pressure of time allowed me to quickly think of something to narrow down my approach for this assignment.


"""
