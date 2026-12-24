#second lrgest number in an array
#Input: arr[] = [12, 35, 1, 10, 34, 1]
#Output: 34

class Solution:
    def secondLargest(self, arr):
        largest = arr[0]
        second_largest = float('-inf')
        for i in arr:
            if i > largest:
                largest = i
        for i in arr:
            if i > second_largest and i != largest:
                second_largest = i
        return second_largest   
arr = list(map(int, input().split()))
obj = Solution()
print(obj.secondLargest(arr))