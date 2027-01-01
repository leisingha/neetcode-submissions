class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        window, countT = {}, {}

        for ch in t:
            countT[ch] = 1 + countT.get(ch, 0)
        
        result = [-1, -1]
        result_length = float('infinity')
        lpointer = 0
        have, need = 0, len(countT)

        for rpointer in range(len(s)):
            window[s[rpointer]] = 1 + window.get(s[rpointer], 0)

            if s[rpointer] in countT and window[s[rpointer]] == countT[s[rpointer]]:
                have += 1
            
            while have == need:
                if (rpointer-lpointer+1) < result_length:
                    result = [lpointer, rpointer]
                    result_length = rpointer-lpointer+1
                
                window[s[lpointer]] -= 1

                if s[lpointer] in countT and window[s[lpointer]] < countT[s[lpointer]]:
                    have -= 1
                
                lpointer += 1
            
        lpointer, rpointer = result

        return s[lpointer:rpointer+1] if result_length < float('infinity') else ''
            

        
