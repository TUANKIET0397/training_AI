import pandas as pd
import random

data = []

cities = ["Ho Chi Minh", "Hanoi", "Da Nang", "Can Tho"]
categories = ["Electronics", "Fashion", "Home", "Sports"]
devices = ["Mobile", "Desktop"]
genders = ["Male", "Female"]

for i in range(1, 201):
    age = random.randint(18, 50)
    income = random.randint(500, 2000)
    visit = random.randint(1, 10)
    time_on_site = random.randint(5, 30)
    pages = random.randint(3, 20)
    cart = random.randint(0, 5)
    prev = random.randint(0, 6)
    
    # Rule fake label
    purchased = 1 if (cart > 2 or time_on_site > 20 or prev > 2) else 0

    data.append([
        i,
        age,
        random.choice(genders),
        income,
        random.choice(cities),
        visit,
        time_on_site,
        pages,
        cart,
        prev,
        random.choice(categories),
        random.choice(devices),
        random.randint(0, 1),
        purchased
    ])

df = pd.DataFrame(data, columns=[
    "customer_id","age","gender","income","city","visit_count",
    "time_on_site","pages_viewed","cart_items","previous_purchases",
    "favorite_category","device","is_weekend","purchased"
])

df.to_csv("customer_behavior.csv", index=False)