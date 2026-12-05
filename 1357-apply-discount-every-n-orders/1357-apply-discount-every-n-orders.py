
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:

        self.customer_count += 1
        eligible = self.customer_count % self.n == 0

        total = 0

        for p, a in zip(product, amount):
            for i in range(len(self.products)):
                if self.products[i] == p:
                    total += self.prices[i] * a
                    break

        if eligible:
            total = total * (100 - self.discount) / 100

        return total





# class Cashier:

#     def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
#         self.n = n
#         self.discount = discount
#         self.products = products
#         self.prices = dict(zip(products, prices))
#         self.customer_count = 0

#     def getBill(self, product: list[int], amount: list[int]) -> float:
#         self.customer_count += 1
#         eligible = self.customer_count % self.n == 0
#         tot = 0
#         for p, a in zip(product, amount):
#             tot += self.prices[p] * a
#         if eligible:
#             ##apply discount
#             tot = tot * (100 - self.discount) / 100
#         return tot


# # Your Cashier object will be instantiated and called as such:
# # obj = Cashier(n, discount, products, prices)
# # param_1 = obj.getBill(product,amount)
