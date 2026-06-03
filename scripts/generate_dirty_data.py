import pandas as pd
import random

names = [
    "John Doe",
    "Mary Smith",
    "David Kim",
    "Grace Wanjiku",
    "Peter Otieno"
]

rows = []

for i in range(1, 501):

    name = random.choice(names)

    email = random.choice([
        f"user{i}@gmail.com",
        f"user{i}gmail.com",
        "",
        f"user{i}@yahoo.com"
    ])

    phone = random.choice([
        "0712345678",
        "712345678",
        "",
        "invalid"
    ])

    age = random.choice([
        random.randint(18, 60),
        None
    ])

    rows.append([
        i,
        name,
        email,
        phone,
        age
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "Customer_ID",
        "Name",
        "Email",
        "Phone",
        "Age"
    ]
)

duplicates = df.sample(20)

df = pd.concat([df, duplicates])

df.to_csv(
    "data/raw/customer_data_raw.csv",
    index=False
)

print("Dirty dataset created.")
