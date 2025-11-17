/**
 * 冒泡排序算法实现 (JavaScript版)
 * @param {number[]} arr - 待排序的数组
 * @returns {number[]} 排序后的数组
 */
function bubbleSort(arr) {
    const n = arr.length;
    
    // 创建数组副本以避免修改原数组
    const sortedArr = [...arr];
    
    for (let i = 0; i < n; i++) {
        let swapped = false;
        
        for (let j = 0; j < n - i - 1; j++) {
            if (sortedArr[j] > sortedArr[j + 1]) {
                // 交换元素
                [sortedArr[j], sortedArr[j + 1]] = [sortedArr[j + 1], sortedArr[j]];
                swapped = true;
            }
        }
        
        // 如果没有发生交换，说明数组已经有序
        if (!swapped) {
            break;
        }
    }
    
    return sortedArr;
}

// 测试用例
const testArray = [64, 34, 25, 12, 22, 11, 90];
console.log("原数组:", testArray);
const sortedArray = bubbleSort(testArray);
console.log("排序后:", sortedArray);

// 其他测试用例
console.log("空数组:", bubbleSort([]));
console.log("单元素:", bubbleSort([42]));
console.log("已排序:", bubbleSort([1, 2, 3, 4, 5]));
console.log("逆序:", bubbleSort([5, 4, 3, 2, 1]));
console.log("有重复元素:", bubbleSort([3, 1, 4, 1, 5, 9, 2, 6, 5]));