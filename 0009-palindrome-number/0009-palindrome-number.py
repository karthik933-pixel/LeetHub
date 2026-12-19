class Solution(object):
    def isPalindrome(self, x):
        x=str(x)
        y=x[::-1]
        print(y)
        return x==y 