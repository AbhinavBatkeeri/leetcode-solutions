class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        f={}
        s=0
        s1=0
        l=0
        for i in range(len(nums)):
            v=nums[i]
            if v in f:
                f[v]+=1
            else:
                f[v]=1
                s+=v
            if i-l+1>k:
                o=nums[l]
                f[o]-=1
                if f[o]==0:
                    del f[o]
                s-=o
                l+=1
            if i-l+1==k and len(f)==k:
                if s>s1:
                    s1=s
        return s1
