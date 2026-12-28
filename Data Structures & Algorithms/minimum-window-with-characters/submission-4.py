class Solution:

    def minWindow(self, s: str, t: str) -> str:
        '''
        Understand:
            - minWindow: [string] [string] -> string
            - given two strings: return the SHORTEST substring of s that contains every char in t, return an "" if DNE 
            - case: len(s) < len(t) -> ""
            - use a freq mapping of t 
            - exs:
                - s="" t="" -> ""
                - s="ab" t="b" -> b
                - s="axaab" t="bxa" -> "axaab"
        '''
        res = ""
        if len(s) < len(t):
            return res
        
        tFreqMapping = {}

        neededCharTotal = len(t)

        for i in range(len(t)):
            tFreqMapping[t[i]] = tFreqMapping.get(t[i], 0) + 1

        windowFreq = {}

        currentChars = 0

        left, right = 0, 0

        while right < len(s):

            if s[right] in tFreqMapping:
                windowFreq[s[right]] = windowFreq.get(s[right], 0) + 1
                
                if windowFreq[s[right]] <= tFreqMapping[s[right]]:
                    currentChars += 1 
            
            if currentChars == neededCharTotal:

                if len(res) == 0:
                    res = s[left:right+1]
                    
                while currentChars == neededCharTotal:
                    if s[left] in windowFreq:
                        windowFreq[s[left]] -= 1
                        if windowFreq[s[left]] < tFreqMapping[s[left]]:
                            currentChars -= 1
                            if right - left + 1 < len(res):
                                res = s[left:right+1]
                    
                    left += 1 

            right += 1
                
        return res

        

