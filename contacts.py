from datetime import datetime

personal_contacts={}
professional_contacts={}
business_contacts={}
favourite_contacts={}

all_contacts = {
    "personal": personal_contacts,
    "professional": professional_contacts,
    "business": business_contacts,
    "favourite": favourite_contacts
}

# UNIQUE CONTACT ID GENERATOR   
def generate_contact_id():
    all_ids = []
    
    for category in all_contacts.values():
        for contact_id in category:
            number = int(contact_id[3:])
            all_ids.append(number)
    next_contact_id = max(all_ids,default=0)+1
    contact_id = "con" + str(next_contact_id)

    return contact_id

# BIRTHDAY INPUT GETTER  
def get_birthday():

    while True:

        birthday = input("Enter Birthday(DD-MM-YY)(optional): ")

        if birthday == "":
            return None
        
        try:
            datetime.strptime(birthday, "%d-%m-%y" )
            return birthday
        
        except ValueError:
            print("Invalid date! Please enter DD-MM-YYYY.")



def add_personal_contact():
    new_contact = {}
    while True:

        full_name = input("Full Name: ").strip()
        if full_name == "":
            print("Name cannnot be empty! \nPlease Enter Name:")
        else:
            break

    nick_name = input("Enter NickName(optional): ").strip()
    while True:
         if nick_name == "":
                        print("Name cannnot be empty! \nPlease Enter Name:")
                    else:
                        break

    prmphone = input("Primary phone Number: ").strip()
    while True:
        if len(prmphone) != 10:
            print("Invalid Number! \nPlease Enter Valid Number!")
        elif not prmphone.isdigit():
            print("Number Must contain only digits! \nPlease Enter Valid Number!")
        else:
             break
        
    additional_phone = input("Additional Phone Number(optional): ").strip() or None
    while True:
        if len(additional_phone) != 10:
            print("Invalid Number! \nPlease Enter Valid Number!")
        elif not additional_phone.isdigit():
            print("Number Must contain only digits! \nPlease Enter Valid Number!")
        else:
            break

    whatsapp = input("Whatsapp Number(optional): ").strip or None
    while True:
        if len(whatsapp) != 10:
            print("Invalid Number! \nPlease Enter Valid Number!")
        elif not whatsapp.isdigit():
            print("Number Must contain only digits! \nPlease Enter Valid Number!")
        else:
            break

    email = input("Email Address(optional): ").strip()
    while True:
        if email == "":
            print("must not be empty! \nPlease Enter email: ")
        elif email == ""

    Address  = input("Address(optional): ") or None
    birthday = get_birthday()

    favourite = input("Add to Favourite? (y/n): ").lower()
    is_favourite = favourite == "y"

    notes = input("Notes: ") or None

    new_contact["Full Name"] = full_name
    new_contact["Nick name"] = nick_name
    new_contact["Primary number"] = prmphone
    new_contact["Addtional Number"] = additional_phone
    new_contact["Whatsapp"] = whatsapp
    new_contact["Email"] = email
    new_contact["Address"] = Address
    new_contact["Favourite"] = is_favourite
    new_contact["Birthday"] = birthday
    new_contact["Notes"] = notes

    return new_contact
   

def add_professional_contact():
    new_contact = {}
    
    full_name = input("Full Name: ")
    nick_name = input("Enter NickName(optional): ")
    
    prmphone = input("Primary phone Number: ")
    additional_phone = input("Additional Phone Number(optional): ") or None
    whatsapp = input("Whatsapp Number(optional): ") or None
    
    email = input("Email Address(optional): ") or None
    offAddress  = input("Office Address(optional): ") or None
    company = input("Company(optional): ") or None
    
    favourite = input("Add to Favourite? (y/n): ").lower()
    is_favourite = favourite == "y"
    
    notes = input("Notes: ") or None
    
    new_contact["Full Name"] = full_name
    new_contact["Nick name"] = nick_name
    new_contact["Primary number"] = prmphone
    new_contact["Addtional Number"] = additional_phone
    new_contact["Whatsapp"] = whatsapp
    new_contact["Email"] = email
    new_contact["Office Address"] = offAddress
    new_contact["Company"] = company
    new_contact["Favourite"] = is_favourite
    new_contact["Notes"] = notes
    
    return new_contact

def add_business_contact():
    new_contact = {}

    full_name = input("Full Name: ")
    business_name = input("Business: (optional): ") or None

    prmphone = input("Primary phone Number: ")
    business_phone = input("Business Phone Number(optional): ") or None
    whatsapp = input("Whatsapp Number(optional): ") or None

    email = input("Email Address(optional): ") or None
    business_Address  = input("Address(optional): ") or None
    website = input("Website(optional): ") or None

    favourite = input("Add to Favourite? (y/n): ").lower()
    is_favourite = favourite == "y"

    notes = input("Notes: ") or None

    new_contact["Full Name"] = full_name
    new_contact["Business name"] = business_name
    new_contact["Primary number"] = prmphone
    new_contact["Business Number"] = business_phone
    new_contact["Whatsapp"] = whatsapp
    new_contact["Email"] = email
    new_contact["Business Address"] = business_Address
    new_contact["Website"] = website
    new_contact["Favourite"] = is_favourite
    new_contact["Notes"] = notes

    return new_contact    



def add_contact():

    while True:
        print("\n1.Personal Contact Type")
        print("2.Professional Contact Type")
        print("3.Business Contact Type")
        print("4.Exit")

        select_contact_type = int(input("\nSelect The Contact Type: "))

        if select_contact_type == 1:

            #Generate Unique Contact Id for the Contact
            contact_id = generate_contact_id()

            #Creating New Personal Contact
            new_contact = add_personal_contact()

            #Appending The newly Created Personal type Contact with its respective Unique contact Id in Persoanl Dictionary  
            all_contacts["personal"][contact_id] = new_contact

            print("\nContact Added Sucessfully!")
            print(f"\nContact Id:{contact_id}")
            
            

        elif select_contact_type == 2:

            #Generate Unique Contact Id for the Contact
            contact_id = generate_contact_id()

            #Creating New Professional Contact
            new_contact = add_professional_contact()

            #Appending The newly Created Professional type Contact with its respective Unique contact Id in Professional Dictionary 
            all_contacts["professional"][contact_id] = new_contact
            
            print("\nContact Added Sucessfully!")
            print(f"\nContact Id:{contact_id}")



        elif select_contact_type == 3:
            
            #Generate Unique Contact Id for the Contact
            contact_id = generate_contact_id()

            #Creating New Business Contact
            new_contact = add_business_contact()

            #Appending The newly Created Business type Contact with its respective Unique contact Id in Business Dictionary
            all_contacts["business"][contact_id] = new_contact
                    
            print("\nContact Added Sucessfully!")
            print(f"\nContact Id:{contact_id}")



        elif select_contact_type == 4:
            print("Back TO Main Menu")
            break

        else:
            print("Invalid Choice" \
                  "please try Again!")