class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = re.sub(r'[^a-z0-9]', '', s.lower())
        i = 0
        while i < (len(cleaned) // 2):
            if cleaned[i] != cleaned[len(cleaned) - 1 - i]:
                return False
            
            i = i + 1
        
        return True


        