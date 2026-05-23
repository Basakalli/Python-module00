def helper_for_recursive(end_day, today):
    if today > end_day:
        print("Harvest time!")
        return
    print ("Day",today)
    helper_for_recursive(end_day,today + 1)
    

def ft_count_harvest_recursive():
    until_days = int(input("Days until harvest: "))
    helper_for_recursive(until_days, 1)


