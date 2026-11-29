# MINI PROJECT 
# UREA BAG BOOKING
print("==========FARMER UREA BOOKING===========") 

Name = input("Enter farmer's name: ")
Number = (input("Enter phone number: "))
Village = input("Enter village name: ")
Urea_bags = int(input("Enter number of urea bags: "))
Urea_bag_price = 900
Total_price = Urea_bags*Urea_bag_price
if Urea_bags <1 :
    print("INVALID QUANTITY")
elif Urea_bags>15 :
    print("UREA BAGS UNAVAILABLE")
else:
    print("BOOKING SUCCESSFUL")

    print("==========BOOKING STATUS==========")
    print("Farmer's_Name: " , Name)
    print("Number of bags: " , Urea_bags)
    print("Phone_Number: " , Number)
    print("Village: " , Village)
    print("price per bag: " , Urea_bag_price)
    print("Price: " , Total_price)