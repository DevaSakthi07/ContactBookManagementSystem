import contacts
import view_contacts
import search
import update

while True:
    print("""====================================
        CONTACT BOOK MANAGEMENT
    ====================================

    1. Add Contact
    2. View All Contacts
    3. Search Contact
    4. Update Contact
    5. Delete Contact
    6. Phone Number Management
    7. Email Management
    8. Group Management
    9. Favourite Management
    10. Interaction History
    11. Sort and Filter Contacts
    12. Generate Reports
    13. Export Contacts
    14. Save Contacts
    15. Exit

    ====================================""")
   
    ch = int(input("Enter Your Choice: "))
   
    if ch == 1:
        contacts.add_contact()

    elif ch == 2:
        view_contacts.view_all_contacts()

    elif ch == 3:
        search.searching()

    elif ch == 4:
        pass
        
    else:
        print("Invalid Choice"  
              "please try Again!") 

    