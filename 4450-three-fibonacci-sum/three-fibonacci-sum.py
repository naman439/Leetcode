class Solution:

    def feb(self, a, b, n) -> bool:

        if (b > n):
            return False

        c = a + b

        sum = a + b + c

        if (sum == n): 
            return True

        return self.feb(b, c, n)


    def threeFibonacciSum(self, n: int) -> bool:
        return self.feb(0, 1, n)