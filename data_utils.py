# data_utils.py
import string

def clean_text(text):
    """Convert text to lowercase and remove punctuation."""
    cleaned = text.lower().translate(str.maketrans('', '', string.punctuation))
    return cleaned

def calculate_mean(numbers):
    """Return the mean of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def filter_above_threshold(numbers, threshold):
    """Return a list of numbers above the given threshold."""
    return [num for num in numbers if num > threshold]