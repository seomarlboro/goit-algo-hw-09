def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin   
    return result

# Тестування функцій
if __name__ == "__main__":
    test_amounts = [113, 63, 99, 1]
    
    for amount in test_amounts:
        result = find_coins_greedy(amount)
        print(f"\nСума: {amount} копійок")
        print(f"Результат: {result}")
        total_coins = sum(result.values())
        print(f"Всього монет: {total_coins}\n")