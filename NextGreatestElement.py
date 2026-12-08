class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [-1] * n
        stack = []

        # Go through the array twice to handle circular movement
        for i in range(2 * n):
            index = i % n

            # Current number is the next greater number for smaller values
            while stack and nums[index] > nums[stack[-1]]:
                prev = stack.pop()
                result[prev] = nums[index]

            # Push each original index only once
            if i < n:
                stack.append(index)

        return result

# Time Complexity: O(n) - We traverse 2n positions; each index is pushed
# and popped at most once.
# Space Complexity: O(n) - The stack and result array can store n elements.
# - Start with an answer array filled with -1.
# - Traverse the array twice to handle the circular part.
# - Use modulo % n to wrap around to the beginning.
# - If the current number is greater than the number at the top of the stack, update its answer.
# - Push indexes only during the first pass so we don't add duplicate indexes.