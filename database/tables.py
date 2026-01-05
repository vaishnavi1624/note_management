from database.connection import database_config, cursor

def create_tables():
    users_table_query = """
                        CREATE TABLE IF NOT EXISTS USERS(
                        USERID INT AUTO_INCREMENT,
                        USERNAME VARCHAR(35) NOT NULL,
                        EMAIL VARCHAR(30) NOT NULL UNIQUE,
                        PASSWORD VARCHAR(25),
                        PRIMARY KEY(USERID)
                        );"""
    cursor.execute(users_table_query)
    print("tables created successfully")