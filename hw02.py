def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    parent = [-1] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin
    
    result = {}
    current = amount
    
    while current > 0:
        coin = parent[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin
    return dict(sorted(result.items()))

if __name__ == "__main__":
    test_amounts = [113, 63, 99, 1]

    for amount in test_amounts:
        result = find_min_coins(amount)
        print(f"Сума: {amount} копійок")
        print(f"Результат: {result}")
        total_coins = sum(result.values())
        print(f"Всього монет: {total_coins}\n")
