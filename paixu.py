import random
import time
import copy
import sys
sys.setrecursionlimit(100000)  # 增加递归深度

class SortCounter:
    """排序算法计数器，用于统计比较和移动次数"""
    
    def __init__(self):
        self.comparisons = 0
        self.moves = 0
    
    def reset(self):
        self.comparisons = 0
        self.moves = 0

# 全局计数器
counter = SortCounter()

def heap_sort(arr):
    """堆排序算法"""
    counter.reset()
    
    def heapify(n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        # 比较左子节点
        if left < n:
            counter.comparisons += 1
            if arr[left] > arr[largest]:
                largest = left
        
        # 比较右子节点
        if right < n:
            counter.comparisons += 1
            if arr[right] > arr[largest]:
                largest = right
        
        # 如果需要交换
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            counter.moves += 3  # 3次移动（交换操作）
            heapify(n, largest)
    
    n = len(arr)
    
    # 构建最大堆
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    
    # 一个个取出元素
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        counter.moves += 3  # 交换操作
        heapify(i, 0)
    
    return counter.comparisons, counter.moves

def merge_sort(arr):
    """归并排序算法"""
    counter.reset()
    
    def merge(left, right):
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            counter.comparisons += 1
            if left[i] <= right[j]:
                result.append(left[i])
                counter.moves += 1
                i += 1
            else:
                result.append(right[j])
                counter.moves += 1
                j += 1
        
        # 添加剩余元素
        while i < len(left):
            result.append(left[i])
            counter.moves += 1
            i += 1
        
        while j < len(right):
            result.append(right[j])
            counter.moves += 1
            j += 1
        
        return result
    
    def sort_helper(arr):
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = sort_helper(arr[:mid])
        right = sort_helper(arr[mid:])
        
        return merge(left, right)
    
    sorted_arr = sort_helper(arr)
    arr[:] = sorted_arr  # 更新原数组
    
    return counter.comparisons, counter.moves

def quick_sort(arr):
    """快速排序算法"""
    counter.reset()
    
    def partition(low, high):
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            counter.comparisons += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                counter.moves += 3  # 交换操作
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        counter.moves += 3  # 交换操作
        return i + 1
    
    def sort_helper(low, high):
        if low < high:
            pi = partition(low, high)
            sort_helper(low, pi - 1)
            sort_helper(pi, high)
    
    sort_helper(0, len(arr) - 1)
    return counter.comparisons, counter.moves

def is_sorted(arr):
    """检查数组是否已排序"""
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
def generate_test_data(size, data_type="random"):
    """生成测试数据集"""
    if data_type == "random":
        return [random.randint(1, size * 10) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reversed":
        return list(range(size, 0, -1))
    elif data_type == "all_same":
        return [42] * size
    elif data_type == "partially_sorted":
        arr = list(range(size))
        # 随机交换一些元素
        for _ in range(size // 10):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr

def test_algorithm(algorithm, data, algorithm_name):
    """测试单个算法"""
    test_data = copy.deepcopy(data)
    
    start_time = time.time()
    comparisons, moves = algorithm(test_data)
    end_time = time.time()
    
    return {
        "algorithm": algorithm_name,
        "time": end_time - start_time,
        "comparisons": comparisons,
        "moves": moves,
        "sorted": is_sorted(test_data),
        "data_size": len(data)
    }

def run_comprehensive_tests():
    """运行全面测试"""
    algorithms = [
        (heap_sort, "堆排序"),
        (merge_sort, "归并排序"),
        (quick_sort, "快速排序")
    ]
    
    data_sizes = [100, 1000, 5000, 10000]
    data_types = ["random", "sorted", "reversed", "all_same", "partially_sorted"]
    
    results = []
    
    for size in data_sizes:
        for data_type in data_types:
            print(f"\n测试数据: {data_type}, 规模: {size}")
            print("=" * 50)
            
            test_data = generate_test_data(size, data_type)
            
            for algorithm, name in algorithms:
                result = test_algorithm(algorithm, test_data, name)
                results.append(result)
                
                print(f"{name:8} | 时间: {result['time']:.6f}s | "
                      f"比较: {result['comparisons']:8} | "
                      f"移动: {result['moves']:8} | "
                      f"正确: {result['sorted']}")
    
    return results

def run_worst_case_analysis():
    """最坏情况分析"""
    print("\n" + "="*60)
    print("最坏情况分析")
    print("="*60)
    
    # 快速排序的最坏情况：已排序数组
    worst_case_data = generate_test_data(1000, "sorted")
    
    algorithms = [
        (heap_sort, "堆排序"),
        (merge_sort, "归并排序"),
        (quick_sort, "快速排序")
    ]
    
    for algorithm, name in algorithms:
        test_data = copy.deepcopy(worst_case_data)
        comparisons, moves = algorithm(test_data)
        print(f"{name}: 比较次数={comparisons}, 移动次数={moves}")

if __name__ == "__main__":
    print("排序算法测试开始...")
    
    # 正确性测试
    print("第一阶段: 正确性测试")
    test_data = generate_test_data(20, "random")
    print(f"测试数据: {test_data}")
    
    for algorithm, name in [(heap_sort, "堆排序"), (merge_sort, "归并排序"), (quick_sort, "快速排序")]:
        test_copy = copy.deepcopy(test_data)
        comparisons, moves = algorithm(test_copy)
        print(f"{name}: {test_copy}, 正确: {is_sorted(test_copy)}")
    
    # 全面性能测试
    print("\n第二阶段: 性能测试")
    results = run_comprehensive_tests()
    
    # 最坏情况分析
    run_worst_case_analysis()
def generate_all_test_cases():
    """生成完整的测试数据集"""
    test_cases = {}
    
    # 不同规模
    sizes = [10, 100, 1000, 5000, 10000]
    
    for size in sizes:
        test_cases[f"random_{size}"] = generate_test_data(size, "random")
        test_cases[f"sorted_{size}"] = generate_test_data(size, "sorted")
        test_cases[f"reversed_{size}"] = generate_test_data(size, "reversed")
        test_cases[f"same_{size}"] = generate_test_data(size, "all_same")
        test_cases[f"partial_{size}"] = generate_test_data(size, "partially_sorted")
    
    return test_cases

# 保存测试数据集
def save_test_cases(test_cases, filename="test_cases.pkl"):
    """保存测试数据集"""
    import pickle
    with open(filename, 'wb') as f:
        pickle.dump(test_cases, f)
    print(f"测试数据集已保存到 {filename}")

# 生成并保存测试数据
if __name__ == "__main__":
    test_cases = generate_all_test_cases()
    save_test_cases(test_cases)
def analyze_results(results):
    """分析测试结果"""
    print("\n" + "="*80)
    print("实验结果分析")
    print("="*80)
    
    # 按算法分组结果
    algorithm_results = {}
    for result in results:
        algo = result["algorithm"]
        if algo not in algorithm_results:
            algorithm_results[algo] = []
        algorithm_results[algo].append(result)
    
    # 分析每种算法
    for algo, algo_results in algorithm_results.items():
        print(f"\n{algo}性能分析:")
        print("-" * 40)
        
        avg_time = sum(r["time"] for r in algo_results) / len(algo_results)
        avg_comparisons = sum(r["comparisons"] for r in algo_results) / len(algo_results)
        avg_moves = sum(r["moves"] for r in algo_results) / len(algo_results)
        
        print(f"平均时间: {avg_time:.6f}s")
        print(f"平均比较次数: {avg_comparisons:.0f}")
        print(f"平均移动次数: {avg_moves:.0f}")
        
        # 找到最坏情况
        worst_time = max(r["time"] for r in algo_results)
        worst_comparisons = max(r["comparisons"] for r in algo_results)
        
        print(f"最坏时间: {worst_time:.6f}s")
        print(f"最大比较次数: {worst_comparisons}")

# 运行分析
analyze_results(results)
