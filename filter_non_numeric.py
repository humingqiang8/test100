def filter_non_numeric(arr):
    """
    过滤掉数组中的非数字元素，只保留数字元素
    
    Args:
        arr: 输入的数组，可能包含各种类型的元素
    
    Returns:
        list: 只包含数字元素的新数组
    """
    numeric_elements = []
    for item in arr:
        # 检查是否为数字类型（int, float）或数字字符串
        if isinstance(item, (int, float)):
            # 排除 NaN 和无穷大
            if not (isinstance(item, float) and (item != item or item == float('inf') or item == float('-inf'))):
                numeric_elements.append(item)
        elif isinstance(item, str):
            # 尝试转换字符串为数字
            try:
                num = float(item)
                # 排除 NaN 和无穷大
                if num == num and num != float('inf') and num != float('-inf'):
                    numeric_elements.append(num)
            except ValueError:
                # 如果无法转换为数字，则跳过
                continue
    return numeric_elements


def bubble_sort(arr):
    """
    使用冒泡排序算法对数字数组进行升序排序
    
    Args:
        arr: 包含数字元素的列表
    
    Returns:
        list: 排序后的列表
    """
    # 首先过滤非数字元素
    arr = filter_non_numeric(arr)
    
    n = len(arr)
    
    # 创建数组副本以避免修改原始数组
    sorted_arr = arr.copy()
    
    # 冒泡排序算法
    for i in range(n):
        # 标记是否发生了交换，用于优化
        swapped = False
        
        # 最后i个元素已经排好序了
        for j in range(0, n - i - 1):
            # 如果当前元素大于下一个元素，则交换
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True
        
        # 如果没有发生交换，说明数组已经排好序
        if not swapped:
            break
    
    return sorted_arr


# 测试函数
if __name__ == "__main__":
    # 测试非数字过滤功能
    test_array = [3, 'hello', 1, '5', 'world', 2.5, '3.14', None, [1, 2], {'a': 1}, 4, float('nan'), float('inf'), '-1.5']
    print("原始数组:", test_array)
    
    filtered = filter_non_numeric(test_array)
    print("过滤后的数字数组:", filtered)
    
    sorted_result = bubble_sort(test_array)
    print("排序后的数组:", sorted_result)