class Solution:
    def printDuplicates(self, arr):
        uni=[]
        dup=[]
        for i in arr:
            if i not in uni:
                uni.append(i)
            else:
                dup.append(i)
        return dup
arr=list(map(int,input().split()))
obj=Solution()
print(obj.printDuplicates(arr))