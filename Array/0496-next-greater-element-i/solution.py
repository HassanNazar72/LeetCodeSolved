class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        next_greater = {}

        for num in nums2:
            while len(stack) > 0 and num > stack[-1]:
                smallernumber = stack.pop()
                next_greater[smallernumber] = num
            stack.append(num)
        ans = []
        for num in nums1:
            if num in next_greater:
                ans.append(next_greater[num])
            else:
                ans.append(-1)
        return ans

        
