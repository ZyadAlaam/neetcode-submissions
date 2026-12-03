class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        temp = {}
        for char in s:
            if char in temp:
                temp[char] += 1
            else:
                temp[char] = 1

        temp2 = {}
        for char in t:
            if char in temp2:
                temp2[char] += 1
            else:
                temp2[char] = 1

        if temp == temp2:
            return True
        return False