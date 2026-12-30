class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        ans = [-1] * len(nums1)

        for i in range(len(nums1)):
            # Find the index of nums1[i] inside nums2
            start_index = nums2.index(nums1[i])
    
            # Start checking from index + 1 to the right
            for j in range(start_index + 1, len(nums2)):
                if nums2[j] > nums1[i]:
                    ans[i] = nums2[j]
                    break  # stop at the FIRST greater element
    
        return ans
        
