
# Given a string s, return true if it is a palindrome, otherwise return false.

# A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.
class Solution:
    def isPalindrome(self, s: str) -> bool:
        ms = "".join(char for char in s if char.isalnum())
        print(ms)
        cs = re.sub(r'[^a-zA-Z0-9]','',s)
        print(cs)
        n = len(cs)
        if cs.lower() == cs[::-1].lower():return True
        else: return False

        