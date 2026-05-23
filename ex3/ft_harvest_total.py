def ft_harvest_total():
    days = 1
    total = 0
    value = 0
    while days <= 3:
        value = input(f"Day {days} harvest: ")
        if value.isdigit():
            days+=1
            total += int(value)
        else:
            print("please write a true value")
    print(f"Total harvest: {total}")
    