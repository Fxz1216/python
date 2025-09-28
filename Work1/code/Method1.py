#全数组排序法
from typing import List

class Solution:
    def findKthLargest(self,nums:List[int],k:int) -> int:
        nums.sort(reverse=True)
        return nums[k-1]

nums=[6,1,2,2,3,4,5]
k=3
s=Solution()
print(s.findKthLargest(nums,k))
