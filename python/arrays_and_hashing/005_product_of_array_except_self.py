class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros_count = 0
        products = []
        product = 1

        for num in nums:
            if num == 0:
                zeros_count += 1
            else:
                product *= num

        for num in nums:
            if num == 0:
                if zeros_count > 1:
                    products.append(0)
                else:
                    products.append(product)
            else:
                if zeros_count > 0:
                    products.append(0)
                else:
                    products.append(product // num)

        return products
