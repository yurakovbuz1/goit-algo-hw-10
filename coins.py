import timeit
def find_coins_greedy(sum: int, coins = [50, 25, 10, 5, 2, 1]):
    change = {}
    for i in range(len(coins)):
        count = sum // coins[i]
        if count > 0:
            sum -= count * coins[i]
            change[coins[i]] = count
        if sum == 0:
            break
    return change


def find_min_coins(sum: int, coins=[50, 25, 10, 5, 2, 1]):
    min_coins_req = [0] + [float('inf')] * sum
    coin_used = [0] * (sum + 1)

    for i in range(1, sum+1):
        for coin in coins:
            if i >= coin and min_coins_req[i - coin] + 1 < min_coins_req[i]:
                min_coins_req[i] = min_coins_req[i - coin] + 1
                coin_used[i] = coin
    
    coins_count = {}
    current_sum = sum

    while current_sum > 0:
        coin = coin_used[current_sum]
        coins_count[coin] = coins_count.get(coin, 0) + 1
        current_sum -= coin
    
    return coins_count


print(f"Greedy time: {timeit.timeit(lambda: find_coins_greedy(356), number=5)*1e3}ms")
# print(find_coins_greedy(129))
print(f"DP time: {timeit.timeit(lambda: find_min_coins(356), number=5)*1e3}ms")