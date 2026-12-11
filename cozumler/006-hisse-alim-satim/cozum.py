def max_profit(prices):
    """Returns the best profit from one buy and one later sell, or 0 if no profit is possible."""
    min_price = float("inf")   # cheapest price seen so far
    best = 0                   # best profit found so far

    for price in prices:
        min_price = min(min_price, price)          # best day to buy up to now
        best = max(best, price - min_price)        # profit if we sell today

    return best


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
    print(max_profit([7, 6, 4, 3, 1]))     # 0
    print(max_profit([2, 4, 1]))           # 2
    print(max_profit([5]))                 # 0
