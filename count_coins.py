def count_coins(coins):

    coin_dict = {"pennies": 0, "nickels": 0, "dimes": 0, "quarters": 0}

    for coin in coins:
        if coin == 1:
            coin_dict["pennies"] += 1
        if coin == 5:
            coin_dict["nickels"] += 1
        if coin == 10:
            coin_dict["dimes"] += 1
        if coin == 25:
            coin_dict["quarters"] += 1

    return coin_dict

if __name__ == "__main__":
    coins = [1, 25, 1, 25, 1, 10, 5]  
    counted_coins = count_coins(coins) 
    assert counted_coins == {"pennies": 3,
                            "quarters": 2,
                            "dimes": 1,
                            "nickels": 1}
    print("passed all tests.")
