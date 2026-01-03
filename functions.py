def get_user_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name
        else:
            print("Name cannot be empty. Please try again.")
    
    return user_name

def get_user_age():
    while True:
        age = int(input("Enter your age: "))
        if age > 0:
            return age
        else:
            print("Age must be a positive number. Please try again.")

        return user_age

def main():
    name = get_user_name()
    age = get_user_age()
    print(f"Hello, {name}! You are {age} years old.")
    
if __name__ == "__main__":
    main()
    