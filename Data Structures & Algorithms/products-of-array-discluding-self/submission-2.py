class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)

        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
            suffix[len(nums)-i-1] = suffix[len(nums)-i] * nums[len(nums)-i]
        
        for i in range(len(nums)):
            output[i] = prefix[i] * suffix[i]

        # output = [1] * len(nums)
        
        # for i in range(len(nums)):
        #     for j in range((len(nums))):
        #         if i != j:
        #             output[j] *= nums[i]
        
        return output