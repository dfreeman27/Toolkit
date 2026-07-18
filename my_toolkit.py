numbers = [85, 92, 78, 92, 88,100,67,95,73,76,62,81]


def calculate_average(numbers):
    """ Returns 0 if the list is empty."""
    if len(numbers) == 0:
        return 0

    total = 0
    for number in numbers:
        total += number

    return total / len(numbers)


def find_max_and_min(numbers):
    """Returns a tuple containing the maximum and minimum values."""
    if len(numbers) == 0:
        return (None, None)

    max_value = numbers[0]
    min_value = numbers[0]

    for number in numbers:
        if number > max_value:
            max_value = number
        if number < min_value:
            min_value = number

    return (max_value, min_value)


def count_occurrences(items, target):
    """Returns the number of times target appears in the list."""
    count = 0

    for item in items:
        if item == target:
            count += 1

    return count


def is_palindrome(text):
    """Returns True if the text is a palindrome (ignoring spaces and capitalization)."""
    cleaned_text = text.replace(" ", "").lower()

    return cleaned_text == cleaned_text[::-1]


def create_report(title, scores):
    """Creates and returns a formatted report."""
    average = calculate_average(scores)
    max_value, min_value = find_max_and_min(scores)

    report = (
        f"{title}\n"
        f"{'-' * len(title)}\n"
        f"Scores: {scores}\n"
        f"Average: {average:.2f}\n"
        f"Highest Score: {max_value}\n"
        f"Lowest Score: {min_value}"
    )

    return report
if __name__ == "__main__":
    # Test each function
    test_scores = [85, 92, 78, 92, 88,100,67,95,73,76,62,81]

    print(f"Average: {calculate_average(test_scores)}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
    print()
    print(create_report("Class Scores", test_scores))

print(calculate_average(numbers))
print(find_max_and_min(numbers))
print(count_occurrences(numbers, 92))
print(is_palindrome("A man a plan a canal Panama"))
print(create_report("Student Score Report", numbers))