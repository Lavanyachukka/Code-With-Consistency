class Solution:
    def plusOne(self, digits):
        x = ''.join(map(str, digits))
        x = int(x) + 1
        return list(map(int, str(x)))

        