import mysql.connector

class mysqldb:

    
    def __init__(self, ip, user, password, db):
        self._ip = ip
        self._user = user
        self._password = password
        self._db = db
        self.connect()



    def connect(self):
        self.connection = mysql.connector.connect(
            host = self._ip,
            user = self._user,
            password = self._password,
            database = self._db
        )

        self._cursor = self.connection.cursor()



    def query(self, query, iterate = False):
        self._cursor.execute(query)
        rows = self._cursor.fetchall()
        return rows
    


    
