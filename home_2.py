sorted_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target_value = 5


def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


index = binary_search(sorted_list, target_value)
if index != -1:
    print(f"Элемент {target_value} найден в индексе {index}")
else:
    print(f"Элемент {target_value} не найден")
