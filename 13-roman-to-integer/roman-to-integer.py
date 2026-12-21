class Solution:

    def getValue(self, c) -> int:
        if(c=='I'): return 1
        if(c=='V'): return 5
        if(c=='X'): return 10
        if(c=='L'): return 50
        if(c=='C'): return 100
        if(c=='D'): return 500
        if(c=='M'): return 1000
        return 0

    def romanToInt(self, s: str) -> int:
        ans = 0

        for i in range(len(s)):
            if(i + 1 < len(s) and self.getValue(s[i]) < self.getValue(s[i + 1])):
                ans -= self.getValue(s[i])
            else:
                ans += self.getValue(s[i])

        return ans