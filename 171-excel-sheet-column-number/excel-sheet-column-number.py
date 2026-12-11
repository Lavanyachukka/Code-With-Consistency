class Solution(object):
    def titleToNumber(self, columnTitle):
        y=0
        sum=0
        for i in range(len(columnTitle)):
            rev=columnTitle[::-1]
            char=rev[i]
            x=ord(char)
            z=x-64
            y=z*26**i
            sum=sum+y
        return sum

        