class Solution:
    def pivotIndex(self, nums):
        s=sum(nums)
        l=0
        for i,n in enumerate(nums):
            if l==s-l-n: return i
            l+=n
        return -1
        