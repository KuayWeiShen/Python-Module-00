def ft_water_reminder() -> None:
    water_date = int(input("Days since last watering: "))
    if water_date > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
