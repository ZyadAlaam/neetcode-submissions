class Solution:

    def encode(self, strs: List[str]) -> str:
        strs = [f'{len(s)}#{s}' for s in strs]
        return "".join(strs)
    def decode(self, s: str) -> List[str]:
        i = 0
        temp = []
        num = ''
        while i < len(s):
            while s[i] in '0123456789':
                num += s[i]
                i += 1
            num = int(num)
            if s[i] == '#':
                i += 1
                temp.append(s[i:i + num])
            i += num
            num = ''
        return temp