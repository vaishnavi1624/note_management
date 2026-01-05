from database.connection import database_config, cursor

# create function defionation for add data to table
def addUser(username:str, email:str, password:str):
    try:
        add_user_query = """
                INSERT INTO USERS(USERNAME, EMAIL, PASSWORD)
                VALUES(%s, %s, %s);"""
        cursor.execute(add_user_query, (username, email, password))
        database_config.commit()
        
        return True
    except Exception as e:
        return f"Something wrong in database/utility.py:{e}"
    
# check weather the user in users table or not
def checkUserStatus(username:str):
    try:
        check_user_query = """SELECT USERID FROM USERS
                            WHERE EMAIL = %s;"""
        cursor.execute(check_user_query,(username,))
        userid = cursor.fetchone()[0] # (userid, )
        return userid
    except Exception as e:
        return f"Something wrong in database/utility.py:{e}"

# get password from database
def getPasswordFromDB(username:str):
    try:
        get_password_query = """SELECT PASSWORD FROM USERS
                            WHERE EMAIL = %s;"""
        cursor.execute(get_password_query,(username,))
        password = cursor.fetchone()[0] # (userid, )
        return password
    except Exception as e:
        return f"Something wrong in database/utility.py:{e}"