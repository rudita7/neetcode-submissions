class Solution:
    def productExceptSelf(self, nums):
        product = [1] * (len(nums))

        for i in range(0, len(product)):
            for j, num in enumerate(nums):
                if j != i:
                    product[i] *= num
        return product
