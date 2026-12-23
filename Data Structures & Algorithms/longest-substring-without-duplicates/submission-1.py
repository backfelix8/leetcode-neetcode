class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = r = 0
        seen = set()
        res = 0

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
            else:
                while s[r] in seen:
                    seen.discard(s[l])
                    l += 1
                seen.add(s[r])
            
            res = max(res, len(seen))
            r += 1
        
        return res

