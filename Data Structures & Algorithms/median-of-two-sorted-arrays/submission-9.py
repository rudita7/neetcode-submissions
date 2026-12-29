class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        l = 0
        r = len(nums1)
        half = (len(nums1)+ len(nums2)+1)//2
        while l <=r:
            if nums1 == []:
                l = 0
                r= len(nums2)-1
                mid = (l+r)//2
                if len(nums2) % 2:
                    median = nums2[mid]
                    break
                else:
                    median = (nums2[mid] + nums2[mid+1])/2
                    break
            elif nums2 == []:
                l = 0
                r= len(nums1)-1
                mid = (l+r)//2
                if len(nums1) % 2:
                    median = nums1[mid]
                    break
                else:
                    median = (nums1[mid] + nums1[mid+1])/2
                    break
            elif nums1 == [] and nums2 == []:
                return []
            mid = (l+r)//2
            i = mid
            j = half - i
            leftA = nums1[i-1] if i > 0 else float('-inf')
            leftB = nums2[j-1] if j > 0 else float('-inf')
            rightA = nums1[i] if i < len(nums1) else float('inf')
            rightB = nums2[j] if j < len(nums2) else float('inf')
            if leftA <= rightB and leftB <= rightA:
                if (len(nums1) + len(nums2)) % 2:
                    median = max(leftB, leftA)
                    break
                else:
                    median = (max(leftB,leftA) + min(rightA, rightB))/2
                    break
            elif leftA > rightB:
                r = mid - 1
            elif leftB > rightA:
                l = mid + 1
        return median
            