
import numpy as np

# Read the number of elements
n = int(input())

# Read the integer elements
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Display mean with 2 decimal places
print("Mean: {:.2f}".format(np.mean(arr)))

# Display elements at indices 1, 3, 5, ...
print("Elements at odd indices:", arr[1::2])

# Add 5 to every element
result = arr + 5

# Display updated array
print("Array after adding 5:", result)

