class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for chunk in strs:
            encoded_string += str(len(chunk)) + '#' + chunk
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            chunk = s[j+1: j+length+1]
            decoded_string.append(chunk)
            i =  j+1+length
        return decoded_string
            


        


        

        