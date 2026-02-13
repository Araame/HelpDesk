import user
import admin
import auth





def user_menu():
    """User menu"""
    while True :
            print("\n===WELCOME TO YOUR TICKET MANAGER")
            print("""\n
                1. Create a ticket\n
                2. My tickets\n
                3. Modify a ticket\n
                4. Log out
            """)

            choice = input("Please make a choice : ")
            match (choice):
                
                case "1":
                    user.create_ticket()
                
                case "2":
                    user.show_my_tickets()
                
                case "3":
                    user.update_ticket()
                
                case "4":
                    exit()

                case _:
                      print("Invalid")



def admin_menu():
    """Admin menu"""
    while True :
            print("\n===WELCOME TO YOUR TICKET MANAGER")
            print("""\n
                1. Create a ticket\n
                2. My tickets\n
                3. Modify a ticket\n
                4. Show all tickets\n
                5. Log out
            """)

            choice = input("Please make a choice : ")
            match (choice):
                
                case "1":
                    user.create_ticket()
                
                case "2":
                    user.show_my_tickets()
                
                case "3":
                    admin.update_ticket_status()
                
                case "4":
                    user.show_my_tickets()

                case "5":
                    exit()                    
                    
                case _:
                      print("Invalid")



def main():
    """Main program"""
    auth.auth_menu()
    
    if auth.get_role() == "admin":
        admin_menu()
    else:
        user_menu()
    print("Invalid credentials")


if __name__ == "__main__":
    main()