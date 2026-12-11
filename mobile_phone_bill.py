#Stefano Tamayo
#CMP-131
#Week 6
#Lab 1
#Mobile Phone Bill
#10/6/26
print("Packages:")
print("A: $39.99/mo, 450 mins included, $0.45/min after")
print("B: $59.99/mo, 900 mins included, $0.40/min after")
print("C: $69.99/mo, Unlimited mins, $0.00/min after")

package = input("Select package (A, B, or C): ")

is_a = package == "A" or package == "a"
is_b = package == "B" or package == "b"
is_c = package == "C" or package == "c"

if not (is_a or is_b or is_c):
    print("Invalid package selection.")
else:
    minutes_used = int(input("Enter minutes used: "))
    if minutes_used < 0:
        print("Minutes cannot be negative.")
    else:
        extra_minutes = 0
        extra_charge = 0.0

        if is_a:
            base_charge = 39.99
            if minutes_used > 450:
                extra_minutes = minutes_used - 450
                extra_charge = extra_minutes * 0.45
        elif is_b:
            base_charge = 59.99
            if minutes_used > 900:
                extra_minutes = minutes_used - 900
                extra_charge = extra_minutes * 0.40
        else:
            base_charge = 69.99

        total_due = base_charge + extra_charge

        print("\nMonthly Bill")
        print(f"Selected package: {package}")
        print(f"Minutes used: {minutes_used}")
        if is_c:
            print("Minutes status: Unlimited minutes")
        print(f"Monthly charge: ${base_charge:.2f}")
        print(f"Additional minutes: {extra_minutes}")
        print(f"Additional charge: ${extra_charge:.2f}")
        print(f"Total due: ${total_due:.2f}")