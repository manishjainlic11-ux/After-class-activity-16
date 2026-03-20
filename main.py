def shutdown():
    print("3 Major conditions required for shutdown: ")
    print("1. There should be no apps running in background")
    print("2. There should be no pending driver or BIOS updates")
    print("3. There should be no hung or unresponsive applications")
    
    x = input("Are all these conditions being followed? (yes/no): ")

    if x.lower() == "no":
        print("So fulfill these conditions first.")
    elif x.lower() == "yes":
        print("Then try shutting down the PC.")
    else:
        print("Invalid input. Please type 'yes' or 'no'.")

shutdown()