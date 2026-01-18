
COINS = (50, 25, 10, 5, 2, 1)

def find_coins_greedy(total):
    i = 0
    coin_set = {}
    while total:
        max_coin_count = total // COINS[i]
        if max_coin_count:
            coin_set[COINS[i]] = max_coin_count
            total -= max_coin_count * COINS[i]
        else:
            i += 1
            if i == len(COINS):
                return None
    return coin_set
    

def find_min_coins(total):
    min_coins = [float("inf")] * (total + 1)
    prev_coin = [-1] * (total + 1)
    min_coins[0] = 0

    for i in range(1, total + 1):
        for c in COINS:
            if i - c >= 0 and min_coins[i - c] + 1 < min_coins[i]:
                min_coins[i] = min_coins[i - c] + 1
                prev_coin[i] = c

    if min_coins[total] == float("inf"):
        return None

    coin_set = {}
    cur = total
    while cur > 0:
        coin = prev_coin[cur]
        coin_set[coin] = 1 if coin not in coin_set else coin_set[coin] + 1
        cur -= coin

    return coin_set


def main():
    in_n = input("Введіть сумму: ")
    try:
        total = abs(int(in_n))
    except ValueError:
        print(f"Невірне число '{in_n}'")
    else:
        coin_set_greedy = find_coins_greedy(total)
        coin_set_dynamic = find_min_coins(total)
        if coin_set_greedy and coin_set_dynamic:
            print("Набір монет (жадібний алгоритм): ", coin_set_greedy)
            print("Набір монет (алгоритм динамічного програмування): ", coin_set_dynamic)
        else:
            print(f"Неможливо представити суму {total} набором монет {COINS}")

if __name__ == "__main__":
    main()