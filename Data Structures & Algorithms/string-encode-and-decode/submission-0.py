class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            res.append(f"{len(s)}#{s}")

        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []

        i = 0
        lengthStart = 0
        while i < len(s):
            if s[i] == "#":
                # get length of string
                num = int(s[lengthStart:i])
                i += 1

                # get string
                string = s[i:i + num]
                res.append(string)

                # update pointers
                lengthStart = i + num
                i = lengthStart
            else: 
                i += 1
                
        return res