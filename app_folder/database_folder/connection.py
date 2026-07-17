import sqlite3

def conectar():
    return sqlite3.connect("app_folder/database_folder/database.db")
    