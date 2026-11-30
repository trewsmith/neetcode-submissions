class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0 
        max_loot_two_houses_back = 0 
        max_loot_one_house_back = 0 

        for current_house_val in nums: 
            current_max_loot = max(current_house_val + max_loot_two_houses_back, max_loot_one_house_back)
            max_loot_two_houses_back = max_loot_one_house_back 
            max_loot_one_house_back = current_max_loot
        return max_loot_one_house_back


