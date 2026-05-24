def ft_count_harvest_iterative():
    until_days = input("Days until harvest: ")
    i = 1
    while int(until_days) >= i:
        print(f"Day {i} ")
        i += 1
    print("Harvest time!")
