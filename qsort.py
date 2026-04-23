def quick_sort(arr):
    """Быстрая сортировка.

    Args:
        arr: массив данных.

    Returns:
        отсортированный массив.
    """


    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


result = quick_sort([3,6,8,4,9,2,1,0])
print(result)