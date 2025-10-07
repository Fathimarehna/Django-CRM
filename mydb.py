import mysql.connector


database=mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',

)


cursorObject=database.cursor()

cursorObject.execute('CREATE DATABASE crmdatabase')

print("all done")