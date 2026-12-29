class Solution(object):
    def isPalindrome(self, s):
        s=s.lower()
        l=0
        r=len(s)-1
        while r>l:
            if not s[l].isalnum():
                l+=1
            elif not s[r].isalnum():
                r-=1
            elif s[r]!=s[l]:
                return False
            else:
                l+=1
                r-=1
        return True