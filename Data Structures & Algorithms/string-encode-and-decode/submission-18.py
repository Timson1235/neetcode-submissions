class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for string in strs:
            s = s + f"{len(string)}" + "#" + string
        print(s)
        return s


    def decode(self, s: str) -> List[str]:
        words = []
        i = 0
        while i < len(s):
            j = s.find("#", i) 
            print(j)
            length = int(s[i:j])
            print(length)         # Zahl zwischen i und j (als int!)
            word = s[j+1:j+1+int(length)]
            words.append(word)
            i = j + 1 + int(length)              # wo beginnt der nächste Block?
        return words
