manager_pin =int(input("Enter the four-digit manager PIN: "))
clearance = int(input("Enter your security clearance (1-10): "))

if manager_pin == 9988 and clearance >=5:
    print("ACCESS STATUS: Vault Unlocked")
else:
    print("ACCESS STATUS: Access Denied - Security Alert")