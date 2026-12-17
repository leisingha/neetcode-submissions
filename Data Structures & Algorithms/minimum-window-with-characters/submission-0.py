class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == '':
            return ''
        
        window, countT = {}, {}

        for ch in t:
            countT[ch] = 1 + countT.get(ch, 0)

        lpointer = 0
        have, need = 0, len(countT)
        result, length  = [-1, -1], float('infinity')

        for rpointer in range(len(s)):
            window[s[rpointer]] = 1 + window.get(s[rpointer], 0)

            if s[rpointer] in countT and countT[s[rpointer]] == window[s[rpointer]]:
                have += 1
            
            while have == need:
                if (rpointer-lpointer+1) < length:
                    result = [lpointer, rpointer]
                    length = rpointer-lpointer+1
                window[s[lpointer]] -= 1
                if s[lpointer] in countT and countT[s[lpointer]] > window[s[lpointer]]:
                    have -= 1
                lpointer += 1
        lpointer, rpointer = result
        return s[lpointer:rpointer+1] if length != float('infinity') else ''
                

