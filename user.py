import mysql.connector
from datetime import datetime
import auth
import user_id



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
            #print("No ticket for you !")
    except Exception as e :
        print(f"This error occurs {e}")
    finally:
        cursor.close()


def update_ticket():
    """Update a ticket while status = Not started"""
    try:
        cursor = connection.cursor()
        query_title = """UPDATE Tickets SET title = %s WHERE id_ticket = %s"""
        query_description = """UPDATE Tickets SET title = %s WHERE id_ticket = %s"""
        query_emergency = """UPDATE Tickets SET title = %s WHERE id_ticket = %s"""

        show_tickets = """SELECT * FROM Tickets JOIN Users ON Users.num_tel = Tickets.owner WHERE num_tel = %s AND status = %s """
        
        cursor.execute(show_tickets, (user_id.user_id, "not started" ))
        for row in cursor.fetchall():
            print(f"{cursor.rowcount}.{row["creation_date"]} \n Title : {row["title"]} \n Description : {row["description"]} \n {row["emergency_level"]}")
        #ticket_id = int(input("Ticket ID : "))
        #modified_item = int(input("What do you want to modify ? \n 1. Title \n 2.Description \n 3.Emergency level"))
        #if modified_item == 1 :
        #title = input("Title : ")
        #cursor.execute(query_title, (title, ticket_id))
        #elif modified_item == 2 :
            #description = input("Description : ")
            #cursor.execute(query_description, (description, ticket_id))
        #elif modified_item == 3 :
            #show_emergency_level()
            #emergency_level = input("Emergency level : ")
            #cursor.execute(query_emergency, (emergency_level, ticket_id))
       # else:
            #print("Invalid")
        connection.commit()
    except Exception as e :
        print(f"This error occurs {e}")
    finally:
        cursor.close()



