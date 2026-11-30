class Solution(object):
    def mySqrt(self, x):
        num=0
        while (num+1)*(num+1)<=x:
            num+=1
        return num

'''class Solution(object): // Too many iterations for large number
    def mySqrt(self, x):
        for i in range(x + 1):
            if i * i > x:
                return i - 1

        return x'''