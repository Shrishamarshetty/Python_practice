class Solution:
    def moveZeroes(self, arr):
        result = []
        for i in arr:
            if i !=0:
                result.append(i)
        for i in arr:
            if i == 0:
                result.append(i)
        return result
arr=list(map(int,input().split()))
obj=Solution()
print(obj.moveZeroes(arr))