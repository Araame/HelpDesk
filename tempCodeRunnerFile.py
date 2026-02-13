connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "ticket_system",
    password = "Dieng"
    )
if connection.is_connected():
    print("Connection estabilished")