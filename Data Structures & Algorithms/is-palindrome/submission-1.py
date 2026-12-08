class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = re.sub(r"[^A-Za-z0-9]", "", s).lower()
        for i,n in enumerate(cleaned):
            j = (len(cleaned) - 1) - i;
            if (cleaned[i] != cleaned[j]):
                return False;
        return True