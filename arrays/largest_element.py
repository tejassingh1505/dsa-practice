# Problem: Find Largest Element in Array
# Platform: Striver A2Z Sheet
# Difficulty: Easy
# Approach: Linear Search - O(n) time, O(1) space

def largest_element(arr):
    if len(arr) == 0:
        print("the array is empty")
        return

    max_value = arr[0]

    for i in arr:
        if i > max_value:
            max_value = i

    return max_value


# Test Cases
print(largest_element([2, 3, 1, 3, 0]))  # 3
print(largest_element([1]))  # 1
print(largest_element([]))  # empty
print(largest_element([-1, -5, -2]))  # -1