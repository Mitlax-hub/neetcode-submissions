class Solution:
    def compress(self, chars: List[str]) -> int:
        w = 0          
        i = 0          
        j = 0         
        while i < len(chars):
            if j == len(chars) or chars[i] != chars[j]:
                chars[w] = chars[i]        
                w += 1
                count = j - i
                if count > 1:
                    for d in str(count):     
                        chars[w] = d
                        w += 1
                i = j                        
            j += 1
        return w
            
                






            
            
            