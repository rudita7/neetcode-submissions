class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
            l , r = 0, len(nums1)
            i = (l+r)//2
            while l <= r:
                i = (l+r)//2
                half = (len(nums1+nums2)+1)//2
                j = half - i
                if nums1 == []:
                    median = (nums2[0]+ nums2[-1])//2
                    break
                if nums2 == []:
                    median = (nums1[0]+ nums1[-1])//2
                    break
                if len(nums1) > len(nums2):
                    nums2, nums1 = nums1, nums2
                leftA = nums1[i-1] if i > 0 else float("-inf")
                rightA = nums1[i] if i < len(nums1) else float("inf")
                leftB = nums2[j-1] if j >0 else float("-inf")
                rightB = nums2[j] if j < len(nums2) else float("inf")
                if leftA <= rightB and leftB <= rightA:
                    if len(nums1+ nums2) % 2:
                        median = max(leftA, leftB)
                    else:
                        median = (max(leftA, leftB) + min(rightA, rightB))/2
                    break
                elif leftB > rightA:
                    l = i + 1
                   
                elif leftA > rightB:
                    r = i - 1
            
            return median