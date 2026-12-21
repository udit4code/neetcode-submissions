class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n >= 0:
            return self.pow_util(x, n)
        else:
            x = 1/x
            return self.pow_util(x, -n)

    def pow_util(self, x: float, n: int) -> float:
        if n == 1:
            return x
        if n == 0:
            return 1.0
        if n % 2 == 0:
            n = n // 2
            y = self.pow_util(x, n)
            return y * y
        else:
            n = n - 1
            n = n // 2
            y = self.pow_util(x , n)
            return y * y * x
        