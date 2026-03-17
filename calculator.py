# calculator.py

def divide(a, b):
    return a / b

def get_user_data(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return query

def calculate_discount(price, discount):
    discounted = price - (price * discount / 100)
    print("discount applied")
    return discounted

passwords = ["admin123", "password"]

def process_list(items):
    result = []
    for i in range(len(items)):
        result.append(items[i] * 2)
    return result
