"""
LeetCode #485: Max Consecutive Ones

Problem:
Given a binary array nums, return the maximum number of consecutive
1's in the array.

Constraints:
1 <= nums.length <= 100000
nums[i] is either 0 or 1

Examples:
Input:
nums = [1, 1, 0, 1, 1, 1]

Output:
    3

Input:
    nums = [1, 0, 1, 1, 0, 1]

Output:
    2

Approach:
Traverse the array while maintaining a count of the current
consecutive sequence of 1's.

If the current element is 1:
    - Increment the current count.
    - Update the maximum count if needed.

If the current element is 0:
    - Reset the current count to 0.

The maximum count encountered during traversal is the answer.

Complexity:
Time: O(n)
Space: O(1)

Patterns:
- Array Traversal
- Running Count
- Sliding Window (Fixed Condition)
"""

from typing import List

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)

        maxNumberOfConsecutive1s = 0
        count = 0

        for i in range(0, n):
            if nums[i] == 1:
                count += 1

                if count > maxNumberOfConsecutive1s:
                    maxNumberOfConsecutive1s = count
            else:
                count = 0

        return maxNumberOfConsecutive1s


"""
Alternative Solution

class OptimizedSolution:
def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
max_count = 0
current_count = 0

    for num in nums:
        if num == 1:
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0

    return max_count

if name == "main":
solution = Solution()
optimized = OptimizedSolution()

assert solution.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
assert solution.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
assert solution.findMaxConsecutiveOnes([1, 1, 1, 1]) == 4
assert solution.findMaxConsecutiveOnes([0, 0, 0]) == 0

assert optimized.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
assert optimized.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
assert optimized.findMaxConsecutiveOnes([1, 1, 1, 1]) == 4
assert optimized.findMaxConsecutiveOnes([0, 0, 0]) == 0

print("All tests passed!")
"""
"""
Additional Notes:

Your solution is already optimal.

Approach:
Maintain a running count of consecutive 1's and reset it
whenever a 0 is encountered.

Complexity:
Time: O(n)
Space: O(1)

The alternative solution performs the same algorithm but uses
direct iteration over values instead of indexing into the array.
Both have identical time and space complexity.
"""