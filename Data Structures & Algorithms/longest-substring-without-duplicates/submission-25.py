class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)== 0:
            return 0
        
        seen = set(s[:1])
        m =1
        r = 1
        l = 0
        while r <len(s):
            if s[r] in seen:
                while s[r] in seen:
                    seen.remove(s[l])
                    l +=1
            seen.add(s[r])
            r +=1
            m = max(m, r-l)
        return m
