class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = ''
        for char in s:
            if char.isalnum():
                temp += char.lower()

        temp2 = ''
        for char in reversed(temp):
            if not char.isalnum():
                continue
            temp2 += char
        if temp2 == temp:
            return True
        return False