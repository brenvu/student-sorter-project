def merge_sort(data, key):
    if len(data) <= 1:
        return data

    middle = len(data) // 2

    left_half = merge_sort(data[:middle], key)
    right_half = merge_sort(data[middle:], key)

    return merge(left_half, right_half, key)


def merge(left, right, key):
    result = []

    a = 0
    b = 0

    while a < len(left) and b < len(right):
        if left[a][key] < right[b][key]:
            result.append(left[a])
            a += 1
        else:
            result.append(right[b])
            b += 1

    while a < len(left):
        result.append(left[a])
        a += 1

    while b < len(right):
        result.append(right[b])
        b += 1

    return result
