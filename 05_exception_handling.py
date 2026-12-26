class InvalidCredentialsError(Exception):
    pass

class AccountBlockedError(Exception):
    pass

users={
    "rohith":{"password":"Rohith@123","is_blocked":False},
    "suresh":{"password":"Suresh@123","is_blocked":True},
    "ramesh":{"password":"Ramesh@123","is_blocked":False}
}

def login(data:dict):
    try:
        username=data["username"]
        password=data["password"]
        if not isinstance(username,str) or not isinstance(password,str):
            raise TypeError("Username and password must be strings")
        if not username.strip() or not password:
            raise ValueError("Username and password cannot be empty")
        if username not in users:
            raise InvalidCredentialsError("Invalid username or password")
        user=users[username]
        if user["password"]!=password:
            raise InvalidCredentialsError("Invalid username or password")
        if user["is_blocked"]:
            raise AccountBlockedError("Your account has been blocked")
        return {"status":"success","message":"Login successful"}
    except KeyError as e:
        return {"status":"failed","message":f"Missing field: {e}"}
    except TypeError as e:
        return {"status":"failed","message":str(e)}
    except ValueError as e:
        return {"status":"failed","message":str(e)}
    except InvalidCredentialsError as e:
        return {"status":"failed","message":str(e)}
    except AccountBlockedError as e:
        return {"status":"failed","message":str(e)}

# 1. Valid login
print(login({"username":"rohith","password":"Rohith@123"}))

# 2. Invalid username
print(login({"username":"kiran","password":"Kiran@123"}))

# 3. Invalid password
print(login({"username":"rohith","password":"wrongpassword"}))

# 4. Blocked account
print(login({"username":"suresh","password":"Suresh@123"}))

# 5. Missing username
print(login({"password":"Rohith@123"}))

# 6. Missing password
print(login({"username":"rohith"}))

# 7. Empty username
print(login({"username":"","password":"Rohith@123"}))

# 8. Invalid datatype
print(login({"username":"rohith","password":12345678}))