class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        rev = nums[::-1]

        pre = [1] * n
        post = [1] * n

        for i in range(n):
            if i > 0:
                pre[i] = nums[i] * pre[i - 1]
                post[i] = rev[i] * post[i - 1]
            else:
                pre[i] = nums[i]
                post[i] = rev[i]

        post = post[::-1]
        res = [1] * n

        for i in range(n):
            if i == 0:
                res[i] = post[i + 1]
            elif i == n - 1:
                res[i] = pre[i - 1]
            else:
                res[i] = pre[i - 1] * post[i + 1]

        return res