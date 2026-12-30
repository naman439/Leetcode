class Solution:
    def kthDistinct(self, arr, k):

        mp = {}

        for s in arr:
            mp[s] = mp.get(s, 0) + 1

        for s in arr:

            if mp[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""