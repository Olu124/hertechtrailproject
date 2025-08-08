# main.p
import data_utils

# 1. Demonstrate clean_text
text = "Hello, World! Python is awesome."
cleaned = data_utils.clean_text(text)
print("Cleaned Text:", cleaned)

# 2. Demonstrate calculate_mean
numbers = [10, 20, 30, 40, 50]
mean = data_utils.calculate_mean(numbers)
print("Mean:", mean)

# 3. Demonstrate filter_above_threshold
filtered = data_utils.filter_above_threshold(numbers, 25)
print("Filtered Numbers (above 25):", filtered)