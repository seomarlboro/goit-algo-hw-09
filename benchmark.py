import time
from hw01 import find_coins_greedy
from hw02 import find_min_coins

def benchmark(test_amounts):
    print("\nПОРІВНЯННЯ ПРОДУКТИВНОСТІ АЛГОРИТМІВ")
    print("-" * 60)
    
    for amount in test_amounts:
        start = time.time()
        for _ in range(1000):
            find_coins_greedy(amount)
        greedy_time = time.time() - start
        
        start = time.time()
        for _ in range(1000):
            find_min_coins(amount)
        dp_time = time.time() - start
        
        print(f"\nСума: {amount} копійок")
        print(f"Жадібний алгоритм: {greedy_time:.6f} сек")
        print(f"Динамічне програмування: {dp_time:.6f} сек")
        print(f"Різниця: {abs(greedy_time - dp_time):.6f} сек")

if __name__ == "__main__":
    test_amounts = [113, 63, 99, 1, 1000, 10000]
    benchmark(test_amounts)
