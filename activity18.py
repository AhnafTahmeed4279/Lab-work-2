hour=int(input("Enter the current hour (0-23): "))
terminal=int(input("Enter the terminal number: "))
if hour>=9 and hour<=16 and terminal<50:
    print("Connection Allowed")
else:
    print("Session Rejected")
    
