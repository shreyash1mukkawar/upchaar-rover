# UPCHAR ROVER AI
# Smart Medical Assistance Rover

import time

battery = 100
location = "Medical Station"

def show_status():
    print("\n--- ROVER STATUS ---")
    print("Battery:", battery, "%")
    print("Location:", location)

def scan_area():
    print("\nScanning surrounding area...")
    time.sleep(1)
    print("Area scanning simulation completed.")

def deliver_medicine():
    global battery, location

    if battery < 20:
        print("Battery low! Recharge required.")
        return

    print("\nMedical delivery started.")

    for i in range(1, 4):
        print("Rover moving... Step", i)
        time.sleep(1)

    battery -= 10
    location = "Patient Location"

    print("Medicine delivery simulation completed.")

def emergency_alert():
    print("\nEmergency assistance requested.")
    print("Please contact the medical team.")
    print("Demo only: No real alert is sent.")

while True:

    print("\n==========================")
    print("      UPCHAR ROVER AI")
    print("==========================")
    print("1. Check Rover Status")
    print("2. Scan Area")
    print("3. Deliver Medicine")
    print("4. Emergency Alert")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_status()

    elif choice == "2":
        scan_area()

    elif choice == "3":
        deliver_medicine()

    elif choice == "4":
        emergency_alert()

    elif choice == "5":
        print("UPCHAR ROVER AI stopped.")
        break

    else:
        print("Invalid choice. Try again.")
