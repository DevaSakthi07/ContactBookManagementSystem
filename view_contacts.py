import contacts

while True:

    def view_all_contacts():

        for category,category_contacts in contacts.all_contacts.items():
                print(f"\n====================== {category.upper()} CONTACTS =================")
        
                if not category_contacts:
                    print("No Contacts Availaible!")
                    continue
        
                for contact_id,details in category_contacts.items():
        
                    print(f"\nCONTACT ID:{contact_id}")
        
                    for key , value in details.items():
                        print(f"{key}: {value}")
        


    def view_personal_contacts():
        pass
    def view_professional_contacts():
        pass
    def view_business_contacts():
        pass