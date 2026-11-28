class Solution(object):
    def plusOne(self, digits):
        result=0
        for num in digits:
            result=result*10+num
        result+=1
        return list(map(int, str(result)))