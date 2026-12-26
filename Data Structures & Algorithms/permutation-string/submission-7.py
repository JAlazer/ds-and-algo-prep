class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        '''
        Understand:
            - checkInclusion: [string] [string] -> [boolean]
            - given: two strings, decide whether s2 contains a permutation of s1
            - note: both strings only contain lowercase chars
            - ex:
                - s1="" s2="" -> true
                - if s1 == s2 -> true
                - if len(s1) > len(s2) -> false
        '''

        if s1 == s2:
            return True
        if len(s1) > len(s2):
            return False
        
        s1FreqCount = {}

        for i in range(len(s1)):
            s1FreqCount[s1[i]] = s1FreqCount.get(s1[i], 0) + 1
        
        windowFreqCount = {}

        left = 0
        right = 0

        while right < len(s2):
            windowFreqCount[s2[right]] = windowFreqCount.get(s2[right], 0) + 1

            windowSize = right - left + 1

            if windowSize == len(s1):
                flag = True
                for key in s1FreqCount:
                    if windowFreqCount.get(key, -1) != s1FreqCount[key]:
                        flag = False
                        break
                if flag:
                    return True
                windowFreqCount[s2[left]] -= 1
                left += 1
                
            right += 1
        
        return False
                


                
            



        