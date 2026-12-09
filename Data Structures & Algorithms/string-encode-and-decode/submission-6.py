class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(f"{len(s)}#{s}")
        return ''.join(encoded)

    def decode(self, s: str) -> List[str]:
        if len(s) < 1:
            return []

        print(s)

        results = []
        current_string = ""
        l_str = ""
        lenght = 0

        i = 0
        while i < len(s):
            while s[i] != '#':
                l_str += s[i]
                i += 1
            
            i += 1
            length = int(l_str)

            for _ in range(length):
                current_string += s[i]
                i += 1

            results.append(current_string)

            length = 0
            l_str = ""
            current_string = ""

        return results


            
