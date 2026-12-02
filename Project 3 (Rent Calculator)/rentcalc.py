##Input 
# Room Rent
# Food & Snacks
# Light_bill
# Water_Bill
# Other Expences 
# no. of Persons who living 

##OUTPUT
# Each person having to pay money

###CODE
Room_rent = int(input("Enter the rent of hodtel/flat : "))
Food = int(input("Enter the expences on foods/snacks : "))
Light_bill = int(input("Enter total light bill : "))
Water_bill = int(input("Enter water bill (If having other then put 0): "))   
Other_expences = int(input("Enter the other expences : "))
persons = int(input("Enter the number of persons living in hostel/flat = "))

if persons > 0:
    Each_person_bill = (Room_rent + Food + Light_bill + Water_bill + Other_expences ) 

    print(f"Total expenses : {Each_person_bill}")
    print("Each person has to pay money for living : " , Each_person_bill / persons)
else:
    print("Number of persons must be greater than 0.")