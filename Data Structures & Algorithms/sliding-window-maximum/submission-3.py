class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        '''
        Understand:
            - monotonically decreasing deque -> que
            - nums = [1, 2, 1, 0, 4, 2, 6], k = 3
            - left = 0, right = 0
            - nums[right] = 1
                - len(que) == 0: que.append(nums[right])
                - right - left + 1 = 1, which is < 3:
                    - right ++
            --> que = [1], res = []
            - nums[right] = 2
                - que[-1] < 2: 
                    - que.pop()
                - len(que) == 0: que.append(nums[right])
                - windowSize = 2, which is < 3:
                    - right++
            - nums[right] = 1
                - que[-1] > 1:
                    - que.append(nums[right])
                - windowSize = 3, which is = 3:
                    - res.append(que[0])
                    - if len(que) == windowSize:
                        que.popleft() -- IMPORTANT, only gonna 
                    - left ++
        '''
        res = []

        que = deque()

        left, right = 0, 0

        while right < len(nums):
            while len(que) > 0 and nums[right] > que[-1]:
                que.pop()
            que.append(nums[right])

            windowSize = right - left + 1

            if windowSize == k:
                res.append(que[0])
                if len(que) == windowSize or nums[left] == que[0]:
                    que.popleft()
                left += 1
            
            right += 1

        return res



        