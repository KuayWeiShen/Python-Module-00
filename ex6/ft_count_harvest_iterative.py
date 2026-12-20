def ft_count_harvest_iterative() -> None:
    harvest_date = int(input("Days until harvest: "))
    i = 1
    while (i <= harvest_date):
        print("Day", i)
        i += 1
    print("Harvest time!")
