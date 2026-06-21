"""
LeetCode #27: Remove Element

Problem:
Given an integer array nums and an integer val, remove all
occurrences of val in nums in-place.

The order of the elements may be changed.

Return the number of elements in nums which are not equal to val.

Let k be the number of elements not equal to val. To be accepted:

- The first k elements of nums should contain the elements
  not equal to val.
- The remaining elements of nums are not important.
- Return k.

Constraints:
0 <= nums.length <= 100
0 <= nums[i] <= 50
0 <= val <= 100

Examples:
Input:
nums = [3, 2, 2, 3]
val = 3

Output:
    k = 2
    nums = [2, 2, _, _]

Input:
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2

Output:
    k = 5
    nums = [0, 1, 3, 0, 4, _, _, _]

Approach:
Create a temporary array containing only the elements
that are not equal to val.

Copy those elements back into nums starting from index 0.

Return the length of the temporary array, which represents
the number of valid elements remaining.

Complexity:
Time: O(n)
Space: O(n)

Patterns:
- Array Traversal
- Filtering
- In-Place Modification
"""

from typing import List
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        tmpArr = []

        for number in nums:
            if number != val:
                tmpArr.append(number)

        for i in range(len(tmpArr)):
            nums[i] = tmpArr[i]

        return len(tmpArr)