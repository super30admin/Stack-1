class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            # Check if today's temperature is higher than previous days
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = i - prev

            # Keep the index until we find a warmer day
            stack.append(i)

        return result

# Time: O(n) - Each index goes into and comes out of the stack once.
# Space: O(n) - We use a stack and a result array.
# - Store the indexes of days in a stack.
# - When today's temperature is warmer than a previous day's temperature, we found its answer.
# - Pop that previous index and calculate the number of days.
# - Keep doing this until the stack is empty or the top temperature is warmer.
# - Days that never get a warmer temperature will remain 0.