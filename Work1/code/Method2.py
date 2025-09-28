#压缩栈
from typing import List

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        stack = []
        for num in nums:
            if len(stack) < k:
                i = 0
                while i < len(stack) and num > stack[i]:
                    i += 1
                stack.insert(i, num)
            else:
                if num > stack[0]:
                    stack.pop(0)
                    i = 0
                    while i < len(stack) and num > stack[i]:
                        i += 1
                    stack.insert(i, num)
        return stack[0]


nums=[6,1,2,2,3,4,5]
k=3
s=Solution()
print(s.findKthLargest(nums,k))   