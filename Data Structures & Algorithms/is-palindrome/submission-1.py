
# Given a string s, return true if it is a palindrome, otherwise return false.

# A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.
class Solution:
    def isPalindrome(self, s: str) -> bool:
        beg = 0
        end = len(s)-1
        while beg < end :
            print(s[beg],s[end])
            if not s[beg].isalnum():
                beg +=1
                continue
            print(s[beg],s[end])
            if not s[end].isalnum():
                end -=1
                continue
            print(s[beg],s[end])
            if s[beg].lower() != s[end].lower():
                print(s[beg],s[end])
                return False
            print(s[beg],s[end])
            beg+=1
            end-=1
        return True

        