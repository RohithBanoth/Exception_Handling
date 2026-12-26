existing_users={"admin","suresh","ramesh"}

def signup(data:dict):
    try:
        username=data["username"]
        password=data["password"]
        if not isinstance(username,str):
            raise TypeError("Username must be a string")
        if not isinstance(password,str):
            raise TypeError("Password must be a string")
        username=username.strip()
        if len(username)<3:
            raise ValueError("Username must contain at least 3 characters")
        if len(password)<8:
            raise ValueError("Password must contain at least 8 characters")
        if username in existing_users:
            raise ValueError("Username already exists")
        existing_users.add(username)
        return {"status":"success","message":"User registered successfully"}
    except KeyError as e:
        return {"status":"failed","message":f"Missing required field: {e}"}
    except TypeError as e:
        return {"status":"failed","message":str(e)}
    except ValueError as e:
        return {"status":"failed","message":str(e)}

# 1. Valid signup
print(signup({"username":"rohith","password":"Rohith@123"}))

# 2. Missing username
print(signup({"password":"Rohith@123"}))

# 3. Missing password
print(signup({"username":"rohith"}))

# 4. Invalid username datatype
print(signup({"username":12345,"password":"Rohith@123"}))

# 5. Invalid password datatype
print(signup({"username":"kiran","password":12345678}))

# 6. Short username
print(signup({"username":"ab","password":"Rohith@123"}))

# 7. Short password
print(signup({"username":"kiran","password":"123"}))

# 8. Existing username
print(signup({"username":"admin","password":"Admin@123"}))

# 9. Empty username
print(signup({"username":"","password":"Rohith@123"}))

# 10. Registering the same user again
print(signup({"username":"rohith","password":"Rohith@123"}))