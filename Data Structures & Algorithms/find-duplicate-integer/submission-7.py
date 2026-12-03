class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[nums[0]]

        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
        print(slow, fast)
        ans = 0
        while ans != fast:
            ans = nums[ans]
            fast = nums[fast]

        return ans
        