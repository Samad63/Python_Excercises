

import numpy as np

# Set the same seed
np.random.seed(42)

# Generate first five random numbers
numbers1 = np.random.normal(size=5)

# Reset the same seed
np.random.seed(42)

# Generate second five random numbers
numbers2 = np.random.normal(size=5)

# Display both arrays
print("First array:", numbers1)
print("Second array:", numbers2)

# Check equality
print("Are both arrays equal?",
      np.array_equal(numbers1, numbers2))
