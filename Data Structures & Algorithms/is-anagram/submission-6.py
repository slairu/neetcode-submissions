class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hashmap = {}

        for i in s:
            hashmap[i] = 1 + hashmap.get(i, 0)
        for j in t:
            if hashmap.get(j, 0) == 0:
                return False
            else:
                hashmap[j] = hashmap[j] - 1
        return True