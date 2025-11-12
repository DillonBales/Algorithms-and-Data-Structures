
def make_change(coin_value_list, change, known_results):
    print("Trying to make change for " + str(change))
    min_coins = change
    if change in coin_value_list:
        known_results[change] = 1 #save the answer
        return 1
    elif known_results[change] > 0: #new base case - just return the answer
        return known_results[change]
    for i in [c for c in coin_value_list if c <= change]:
        num_coins = 1 + make_change(coin_value_list, change - i, known_results)
        if num_coins < min_coins:
                min_coins = num_coins
        known_results[change] = min_coins #save the answer
    return min_coins

print(make_change([1, 5, 10, 25], 63, [0] * 64))
print(make_change([1, 5, 10, 25], 15, [0] * 64))