class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)
        total = m + n
        half = (total + 1) // 2

        # make nums1 the smaller array
        if n < m:
            nums1, nums2 = nums2, nums1
            m, n = n, m

        # binary search the partition position, not an element index
        l = 0
        r = m
        while l <= r:
            mid1 = (l + r) // 2
            mid2 = half - mid1

            # check the split is correct
            leftNum1 = float("-inf") if mid1 == 0 else nums1[mid1 - 1]
            rightNum1 = float("inf") if mid1 == m else nums1[mid1]
            leftNum2 = float("-inf") if mid2 == 0 else nums2[mid2 - 1]
            rightNum2 = float("inf") if mid2 == n else nums2[mid2]

            if leftNum1 > rightNum2:
                r = mid1 - 1
            elif leftNum2 > rightNum1:
                l = mid1 + 1
            else:
                if total % 2 == 0:
                    return (max(leftNum1, leftNum2) + min(rightNum1, rightNum2)) / 2
                # one extra element on the left side due to half logic up above
                return max(leftNum1, leftNum2)
            
        return 0