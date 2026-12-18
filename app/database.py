import mysql.connector


def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="621814203Aa",
        database="smart_complaint_router"
    )

    return connection