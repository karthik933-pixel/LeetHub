class Solution(object):
    def selfDividingNumbers(self, left, right):
        res=[]
        for n in range(left,right+1):
            x,ok=n,True
            while x:
                d=x%10
                if d==0 or n%d:
                    ok=False
                    break
                x//=10
            if ok:res.append(n)
        return res