#Input: [10, 20, 30, 40, 50]
#Output: [50, 20, 30, 40, 10]

class Solution:
    def interchangeFirstandLast(self, arr):
        if len(arr) < 2:
            return arr
        arr[0], arr[-1] = arr[-1], arr[0]
        return arr
arr = list(map(int, input("Enter array elements: ").split()))
obj = Solution()
print(obj.interchangeFirstandLast(arr))