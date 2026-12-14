class Solution(object):
    def maximumProduct(self, nums):
        n=len(nums)
        nums.sort()
        if n==3:
            return nums[0]*nums[1]*nums[2]
        else:
            p1=nums[-1]*nums[-2]*nums[-3]
            p2=nums[0]*nums[1]*nums[-1]
            p3=nums[0]*nums[-1]*nums[-2]
            p4=nums[1]*nums[-1]*nums[-2]
            return max(p1,p2,p3,p4)


        