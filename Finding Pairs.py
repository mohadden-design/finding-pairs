def find_pairs(arr, target):
# Create an empty list to store pairs
    pairs = []
# Loop for the array
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
# Checking if the sum of the pair is equals to the target
            if arr[i] + arr[j] == target:
                pairs.append((arr[i], arr[j]))
# Returning the list of pairs
    return pairs
# Example input
array = [1, 2, 3, 4, 5]
target = 6
# Calling the function
result = find_pairs(array, target)
# Printing the result
print("Array:", array)
print("Target:", target)
print("Pairs:", result)