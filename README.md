# Pedidos-Cafeteria

### Description
Backend Project to managment Delivery and Coffee's en the Coffee Shop (Simulated)

### Features project

Managment Coffee in the Shop
- Show Coffee's sales
- Create a new Coffee for Sale of the Client
- Delete a Coffee of the Shop Coffee

Manage the delivery Client's
- Create new order for the Client
- Show a order filter by Client name
- Modify a order comparated if the Coffee type to want client exists or not in the Shop
- Cancel a order by Client

This project is development for apply and practicin concepts of Django as models and ORM
methods. Soon append a DataBase with MySQL for storage data of the Coffee and Order's

### Structure Project

```text
coffee_shop/        # Project 1: Main Project of Coffee Shop
|
|-- settings.py     # Config main
|
|-- coffee_data/    # App 1: Data of Coffees availability
|   |...
|
|-- orders          # App 2: User Request
|   |...
|
|-- database        # DataBase 1: Coffee's data and Request user
|   |...
|
|-- manage.py
