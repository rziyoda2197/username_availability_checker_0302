existing_users = ["admin", "ziyoda", "user123", "backend_dev"]

username = input("Enter username: ").strip()

if len(username) < 3:
    print("Username must be at least 3 characters.")
elif username in existing_users:
    print("Username is already taken.")
else:
    print("Username is available.")
