measurment_being_converted = input(
    "Measurment to be converted (Length, Temp, Weight, Speed): ")

while measurment_being_converted.lower() != "term":
    if measurment_being_converted.lower() == "temp":
        temp = float(input("How many degrees is it?: "))
        unit = input("What temp. unit are you using? (C/F): ")
        if unit.lower() == "c" or unit.lower() == "celsius":
            print(f"it is {round(temp * 1.8 + 32, 2)} degrees Fahrenheit")
        elif unit.lower() == "f" or unit.lower() == "fahrenheit":
            print(f"it is {round((temp - 32) / 1.8, 2)} degrees celsius")
        keep_going = input("Do you need to convert something else? (Y/N): ")
        if keep_going.lower() == "y":
            measurment_being_converted = input(
                "What else do you need converted? (Length, Temp., Weight, Speed): ")
        elif keep_going.lower() == "n":
            measurment_being_converted = "term"
    elif measurment_being_converted.lower() == "length":
        length = float(input("Distance to be converted: "))
        length_unit = input("What length unit do you use? (F/M): ")
        if length_unit.lower() == "f":
            print(f"that would be {round(length * 0.3048, 2)} meters")
        elif length_unit.lower() == "m":
            print(f"that would be {round(length * 3.28084, 2)} feet")
        keep_going = input("Do you need to convert something else? (Y/N): ")
        if keep_going.lower() == "y":
            measurment_being_converted = input(
                "What else do you need converted? (Length, Temp., Weight, Speed): ")
        elif keep_going.lower() == "n":
            measurment_being_converted = "term"
    elif measurment_being_converted.lower() == "weight":
        weight = float(input("How heavy is it?: "))
        weight_unit = input("What weight unit do you use? (LBS/KG): ")
        if weight_unit.lower() == "lbs":
            print(f"That would be {round(weight / 2.205, 2)} KG")
        elif weight_unit.lower() == "kg":
            print(f"that would be {round(weight * 2.205, 2)} LBS")
        keep_going = input("Do you need to convert something else? (Y/N): ")
        if keep_going.lower() == "y":
            measurment_being_converted = input(
                "What else do you need converted? (Length, Temp., Weight, Speed): ")
        elif keep_going.lower() == "n":
            measurment_being_converted = "term"
    elif measurment_being_converted.lower() == "speed":
        speed = float(input("What's the speed?: "))
        speed_unit = input("What speed measuring unit do you use? (MPH/KMH): ")
        if speed_unit.lower() == "mph":
            print(f"That would be {round(speed * 1.609, 2)} KMH")
        elif speed_unit.lower() == "kmh":
            print(f"that would be {round(speed / 1.609, 2)} MPH")
        keep_going = input("Do you need to convert something else? (Y/N): ")
        if keep_going.lower() == "y":
            measurment_being_converted = input(
                "What else do you need converted? (Length, Temp., Weight, Speed): ")
        elif keep_going.lower() == "n":
            measurment_being_converted = "term"
else:
    print("Come again soon!")
    quit()
