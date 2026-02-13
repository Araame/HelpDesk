import mysql.connector
import getpass
import bcrypt
import user_id

current_user_email = ""

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "ticket_system",
    password = "Dieng"
    )
if connection.is_connected():
    print("Connection estabilished")


def signup():
    """Sign up"""
    try:
        print("\n ==SIGN UP==")
        cursor =  connection.cursor()
        query = """INSERT INTO Users(firstname, lastname, num_tel, work, email, password) VALUES (%s, %s, %s, %s, %s, %s)"""
        firstname = input("Firstname :").capitalize()
        lastname = input("Lastname : ").upper()
        num_tel = input("Call number : ").strip()
        work = input("Work :")
        email = input("Email :")
        password = getpass.getpass("Password : ")
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        cursor.execute(query, (firstname, lastname, num_tel, work, email,hashed_password))
        connection.commit()
        print("Signed up successfully !")
    except Exception as e :
            print(f"This error occurs {e}")

    finally:
            cursor.close()


def signin():
    """Sign in"""
    while True:
        try:
            print("\n ==SIGN IN==\n")
            cursor = connection.cursor(dictionary=True)
            email = input("Email : ")
            query = """SELECT * FROM Users WHERE email = %s"""
            cursor.execute(query, (email,))
            current_user = cursor.fetchone()
            password = getpass.getpass("Password : ")
            verified_password = current_user["password"]
            checked_password = bcrypt.checkpw(password.encode(), verified_password.encode())
            if checked_password :
                print(f"\n Welcome {current_user["firstname"]} {current_user["lastname"]}")
                user_id.user_id = current_user["num_tel"]
                break
            else:
                print("Incorrect credentials")
        except Exception as e :
            print(f"This error occurs {e}")
        finally:
            cursor.close()


def get_role():
    """Get current user's role"""
    try:
        cursor = connection.cursor(dictionary = True)
        query = """SELECT * FROM Users WHERE num_tel = %s"""
        cursor.execute(query, (user_id.user_id,))
        current_user = cursor.fetchone()
        return current_user["role"]
    except Exception as e :
         print(f"This error occurs {e}")
    finally:
         cursor.close()

   


def get_id():
    """Get the current user role"""
    return user_id.user_id


def auth_menu():
    while True:
        print("WELCOME TO TICKET MANAGER")
        print("1. Sign up \n" \
        "2. Sign in \n" \
        "0. Exit")
        choice = input("Please make a choice : ")
        match choice :
            case "1":
                signup()
                break
            case "2":
                signin()
                break
            case "3":
                exit()
            case _:
                print("Invalid")

