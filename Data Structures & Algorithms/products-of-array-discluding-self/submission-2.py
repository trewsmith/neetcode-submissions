class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_elements = len(nums)
        result_products = [1] * total_elements

        running_prefix_product = 1 
        for current_index in range(total_elements):
            result_products[current_index] = running_prefix_product 
            running_prefix_product *= nums[current_index]

            running_suffix_product = 1
        for current_index in range(total_elements -1, -1, -1):
            result_products[current_index] *= running_suffix_product
            running_suffix_product *= nums[current_index]
        return result_products
