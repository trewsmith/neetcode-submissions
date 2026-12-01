class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_characters = set()
        left_pointer = 0 
        maximum_length = 0
        
        for right_pointer in range(len(s)):
            current_character = s[right_pointer]
            while current_character in seen_characters: 
                seen_characters.remove(s[left_pointer])
                left_pointer += 1 

            seen_characters.add(current_character)

            current_window_length = right_pointer - left_pointer + 1 
            if current_window_length > maximum_length: 
                maximum_length = current_window_length 
        return maximum_length


        