class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        total_days = len(temperatures)
        wait_days = [0] * total_days
        index_stack = []

        for current_day_index in range(total_days):
            current_temperature = temperatures[current_day_index]
            while (index_stack and current_temperature > temperatures[index_stack[-1]]):
                previous_day_index = index_stack.pop()
                wait_days[previous_day_index] = (current_day_index - previous_day_index)
            index_stack.append(current_day_index)

        return wait_days