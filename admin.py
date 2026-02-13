import mysql.connector
import user_id
import auth
import datetime

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "ticket_system",
    password = "Dieng"
    )
if connection.is_connected():
    print("Connection estabilished")


def show_emergency_level():
    """Show emergency level for tickets"""
    print("1. Low \n" \
        "2. Middle \n" \
        "3. High \n") 


def create_ticket():
    "Create a ticket"
    try:
        cursor = connection.cursor()
        query = """INSERT INTO Tickets(title, description, emergency_level, creation_date, owner) VALUES (%s, %s, %s, %s, %s)"""
        print("\n CREATE A TICKET \n")
        title = input("Title :")
        description = input("Description : ")
        show_emergency_level()
        emergency_level = int(input("Emergency level (choose a number) :"))
        match (emergency_level):
            case 1 :
                emergency_level = "low"
            case 2 :
                emergency_level = "middle"
            case 3 :
                emergency_level = "high"
            case _ :
                print("Invalid")
        creation_date = datetime.today()
        owner_id = auth.get_id()
        cursor.execute(query, (title, description, emergency_level, creation_date, owner_id))
        connection.commit()
        print(f"Ticket {title} is created !")
    except Exception as e :
        print(f"This error occurs {e}")
    finally:
        cursor.close()

def show_my_tickets():
    """Show current user's tickets"""
    print("\n HERE ARE YOUR TICKETS \n")
    try:
        cursor = connection.cursor(dictionary=True)
        query = """SELECT * FROM Tickets JOIN Users ON Users.num_tel = Tickets.owner WHERE num_tel = %s"""
        cursor.execute(query, (user_id.user_id,))
        for row in cursor.fetchall():
            print(f"{cursor.rowcount}.{row["creation_date"]} \n Title : {row["title"]} \n Description : {row["description"]} \n Level : {row["emergency_level"]}")
    except Exception as e :
        print(f"This error occurs {e}")
    finally:
        cursor.close()


def show_all_tickets():
    """Show list of tickets"""
    print("\n HERE ARE ALL TICKETS \n")
    role = auth.get_role()
    if role == "admin":
        try:
            cursor = connection.cursor(dictionary=True)
            query = """SELECT * FROM Tickets JOIN Users ON Users.num_tel = Tickets.owner"""
            cursor.execute(query)
            for row in cursor.fetchall():
                print(f"\n Owner : {row["firstname"]} {row["lastname"]} \n Call number : {row["owner"]} \n {cursor.rowcount}.{row["creation_date"]} \n Title : {row["title"]} \n Description : {row["description"]} \n Level : {row["emergency_level"]} \n  \n")
        except Exception as e :
            print(f"This error occurs {e}")
        finally:
            cursor.close()
    else :
        print("Access denied !")

def show_not_started_ticket():
    """Show tickets that have not been handled"""
    role = auth.get_role()
    if role == "admin":
        print("\n Tickets that are not treated \n")
        cursor = connection.cursor(dictionary=True)
        query = """SELECT * FROM TICKETS WHERE status = %s"""
        cursor.execute(query, ("not started"))
        for row in cursor.fetchall():
                print(f"\n Owner : {row["firstname"]} {row["lastname"]} \n Call number : {row["owner"]} \n {cursor.rowcount}.{row["creation_date"]} \n Title : {row["title"]} \n Description : {row["description"]} \n Level : {row["emergency_level"]} \n  \n")

    else :
        print("Access denied !")

def update_ticket_status():
    """Change a ticket's status"""
    role = auth.get_role()
    if role == "admin":
        cursor = connection.cursor(dictionary=True)
        updating_query = """UPDATE Tickets SET status = %s WHERE id_ticket = %s"""
        query = """SELECT * FROM Tickets JOIN Users ON Tickets.owner = Users.num_tel WHERE status = %s"""
        cursor.execute(query, ("not started",))
        for row in cursor.fetchall():
                print(f"\n Owner : {row["firstname"]} {row["lastname"]} \n Call number : {row["owner"]} \n {cursor.rowcount}.{row["creation_date"]} \n Title : {row["title"]} \n Description : {row["description"]} \n Level : {row["emergency_level"]} \n  \n")
                while True:
                    new_status = input("New status : ")
                    if new_status in ["in progress", "done"]:
                        cursor.execute(updating_query, (new_status, row["id_ticket"]))
                        connection.commit()
                        print("Status changed")
                        break;
                    else :
                        print("Invalid status")
    else : 
        print("Access denied !")


                    


