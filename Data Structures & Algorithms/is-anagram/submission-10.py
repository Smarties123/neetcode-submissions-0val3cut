class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        letter_map = {}

        for i in s:
            if i not in letter_map:
                letter_map[i] = 1
            else:
                letter_map[i] += 1
        
        for j in t:
            if j not in letter_map:
                return False
            else:
                letter_map[j] -= 1

        for i in letter_map:
            if letter_map[i] != 0:
                return False
        
        return True