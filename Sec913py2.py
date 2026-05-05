products=[
    {"name":"iPhone", "price":999},
    {"name":"iPad", "price":799},
    {"name":"MacBook", "price":1299},
    {"name":"Apple Watch", "price":399},
    {"name":"AirPods", "price":199},
    {"name":"Apple TV", "price":179}
]
min_price=int(input("Enter minimum price: "))
max_price=int(input("Enter maximum price: "))

filtered =[p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products=sorted(filtered, key=lambda x: x["price"])

#Display results
for p in sorted_products:
    print(p["name"], "-", p["price"])