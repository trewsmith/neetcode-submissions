class Solution:
    def partition(self, s: str) -> List[List[str]]:
        all_valid_partitions : List[List[str]] = []
        current_partition_path: List[str] = []
        total_length = len(s)

        def is_palindrome(left_pointer:int, right_pointer: int) -> bool: 
            while (left_pointer < right_pointer):
                if s[left_pointer] != s[right_pointer]:
                    return False 
                left_pointer += 1 
                right_pointer -= 1 
            return True 

        def backtrack_search(start_index: int) -> None: 
            if start_index == total_length: 
                all_valid_partitions.append(list(current_partition_path))
                return 
            
            for end_index in range(start_index, total_length):
                if is_palindrome(start_index, end_index):
                    candidate_substring = s[start_index : end_index + 1]

                    current_partition_path.append(candidate_substring)

                    backtrack_search(end_index + 1)
                    current_partition_path.pop()
        backtrack_search(0)
        return all_valid_partitions