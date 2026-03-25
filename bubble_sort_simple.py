def bubble_sort(arr):
    """
    简洁版冒泡排序实现
    :param arr: 待排序的列表
    :return: 排序后的列表
    """
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr


# 测试
if __name__ == "__main__":
    test_list = [64, 34, 25, 12, 22, 11, 90]
    print("原数组:", test_list)
    sorted_list = bubble_sort(test_list.copy())
    print("排序后:", sorted_list)