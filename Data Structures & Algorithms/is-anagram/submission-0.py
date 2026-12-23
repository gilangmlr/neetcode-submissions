class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_freq = {}
        for c in s:
            if c in s_freq:
                s_freq[c] += 1
            else:
                s_freq[c] = 1

        t_freq = {}
        for c in t:
            if c not in s_freq:
                return False
            if c in t_freq:
                t_freq[c] += 1
            else:
                t_freq[c] = 1

        same_chars = len(s_freq) == len(t_freq)

        if not same_chars:
            return False

        for c in s_freq:
            if s_freq[c] != t_freq[c]:
                return False

        return True

