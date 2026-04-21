# JudyCab Fare Calculator (Final Version)

def calculate_fare(distance, vehicle, hour):
    rate_card = {
        "ECONOMY": 10,
        "PREMIUM": 18,
        "SUV": 25
    }

    # check vehicle type
    if vehicle not in rate_card:
        return None, None

    base_fare = distance * rate_card[vehicle]

    # surge pricing
    surge = False
    if 17 <= hour <= 20:
        base_fare = base_fare * 1.5
        surge = True

    return base_fare, surge


# main program
while True:
    print("\n====== JudyCab Fare Estimator ======")

    try:
        distance = float(input("Enter distance (km): "))

        if distance <= 0:
            print("Distance must be greater than 0")
            continue

        # convert input to uppercase (fix for bug)
        vehicle = input("Enter vehicle type (Economy/Premium/SUV): ").upper()

        hour = int(input("Enter time in hours(0-23): "))

        if hour < 0 or hour > 23:
            print("Invalid hour! Enter between 0 and 23.")
            continue

        fare, surge_applied = calculate_fare(distance, vehicle, hour)

        if fare is None:
            print("Service Not Available for selected vehicle type.")
        else:
            print("\n------ Price Receipt ------")
            print("Distance:", distance, "km")
            print("Vehicle:", vehicle.capitalize())

            # show base fare
            base = distance * {"ECONOMY":10,"PREMIUM":18,"SUV":25}[vehicle]
            print("Base Fare: ₹", base)

            if surge_applied:
                print("Surge Applied: YES (Peak hours)")
            else:
                print("Surge Applied: NO")

            print("Final Fare: ₹", round(fare, 2))
            print("---------------------------")

    except ValueError:
        print("Invalid input! Please enter correct values.")

    again = input("\nDo you want another estimate? (y/n): ")
    if again.lower() != 'y':
        print("Thank you for using JudyCab 🚖")
        break
