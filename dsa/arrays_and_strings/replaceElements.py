"""
LeetCode #1299: Replace Elements With Greatest Element On Right Side

Problem:
Given an array arr, replace every element with the greatest element
among the elements to its right, and replace the last element with -1.

Return the array.

Constraints:
1 <= arr.length <= 10,000
0 <= arr[i] <= 100,000

Examples:
Input:
    arr = [2, 4, 5, 3, 1, 2]

Output:
    [5, 5, 3, 2, 2, -1]

Input:
    arr = [3, 3]

Output:
    [3, -1]

Approach:
Traverse the array from right to left while keeping track of the
largest number seen so far to the right of the current index.

- Create a result array and set its last element to -1.
- For each index from the second last down to 0, update the maximum
  with arr[i + 1] and store it at position i.

Complexity:
Time: O(n)
Space: O(n)

Patterns:
- Array Traversal
- Reverse Iteration
- Running Maximum
"""

from typing import List

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        length = len(arr)
        ans = [0]*length
        maxNumber = 0
        ans[length-1] = -1
        for i in range(length-2, -1, -1):
            maxNumber = max(arr[i+1], maxNumber)
            ans[i] = maxNumber

        return ans
