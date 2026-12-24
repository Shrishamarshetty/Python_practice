class Solution:
    def firstRepeating(self, arr):
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] == arr[j]:
                    return arr[i]
        return -1
arr = [10, 5, 3, 4, 3, 5, 6]
obj = Solution()
print(obj.firstRepeating(arr))