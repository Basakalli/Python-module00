def ft_plant_age():
    flag = 1
    while(flag == 1):
        plant_age = input("Enter plant age in days: ")
        if plant_age.isdigit():
            if int(plant_age) < 60:
                print("Plant needs more time to grow.")
            else:
                print("Plant is ready to harvest!")
            flag = 0    
        else:
            print("Please write a true value")
    

