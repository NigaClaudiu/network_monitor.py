

def show_menu():

    print("========================================")
    print("            NETWORK MONITOR             ")
    print("========================================")

    print("1.Check Internet")
    print("2.Check Server")
    print("3.Exit")
    print()
def show_summary():
    print("=========NETWORK SUMMARY==========")
internet_checks = 0
server_checks = 0

while True:
    show_menu()


    check = input("Enter your choice: ")
    if check == "1":
        print("Checking internet...")
        internet_checks += 1
    elif check == "2":
        print("Checking server...")
        server_checks += 1
    elif check == "3":
        print("Exiting...")
        show_summary()
        break
    else:
        print("Invalid option!")
total_checks = internet_checks + server_checks

if total_checks > 0:
    internet_percentage = internet_checks / total_checks * 100
    checks_percentage = server_checks / total_checks * 100
    print(f"Percentage of internet checks: {internet_percentage:.2f}")
    print(f"Percentage of server checks: {checks_percentage:.2f}")
else:
    print("No internet checks found!")

print(f"Total internet checks: {internet_checks}")
print(f"Total server checks: {server_checks}")

if total_checks >= 5:
    print("Good activity")
elif total_checks >= 1 and total_checks <= 4:
    print("Low activity")
else:
    print("No activity recorded")