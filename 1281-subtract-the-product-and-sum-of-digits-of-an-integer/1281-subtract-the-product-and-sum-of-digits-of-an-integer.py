class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product_value=1
        sum_value=0
        s=str(n)

        for i in s:
            d=int(i)
            product_value*=d
            sum_value+=d
        
        return product_value-sum_value
        