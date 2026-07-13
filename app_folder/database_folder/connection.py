import sqlite3
import connection

def conectar():
    return sqlite3.connect("database.db")
    