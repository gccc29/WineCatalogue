from multiprocessing import Value
from location import Location_id
# from wine import add_wine
import sqlite3

# Initialise locations
# left_fridge = Location("Left Wine Fridge", True, [])
# right_fridge = Location("Right Wine Fridge", True, [])
# main_fridge = Location("Main Fridge", True, [])
# wine_rack = Location("Wine rack", False, [])
# floor = Location("The Floor", False, [])
# location_list: list[Location] = [left_fridge, right_fridge, main_fridge, wine_rack, floor]

def main () -> None:
    running = True

    # start connection - needs to be closed on exit
    conn = sqlite3.connect("wines.db")
    # initialise database with helper func
    initialise(conn)

    while running:
        while True:
            try:
                instruction = int(input("""Enter an instruction by number:\n
1. Add a wine
2. Remove a wine
3. See list
4. Exit
"""))
                if 0 < instruction < 5:
                    break
                print("Please enter a valid number")
                continue
            except ValueError:
                print("Please enter a valid number only")

        match instruction:
            case 1:
                add_wine_func(conn)
            case 2:
                delete_wine(conn)
            case 3:
                show_wines(conn)
            case 4:
                conn.close()
                return
            case _:
                print("This instruction was not valid.  The program will now quit.")
                conn.close()
                return




def add_wine_func(conn) -> None:
    #Initialise variables:
    name: str | None = None
    year: int | None = None
    grape: str | None = None
    country: str | None = None
    cost: int | None = None
    location: Location_id = Location_id.WINE_RACK

    waiting_case_1 = True
    while waiting_case_1:
        # Enter wine name
        name = input("Wine name: ")
        # Enter wine vintage
        while True:
            try:
                year = int(input("Vintage: "))
                break
            except ValueError:
                print("Year must be a whole number")
        # Varietal
        grape = input("Grape varietal: ")
        # Region
        country = input("Country/region: ")
        # Cost
        while True:
            try:
                cost = int(input("Cost of the bottle: "))
                break
            except ValueError:
                print("Cost must be a whole number")
        new_wine: tuple = (name, year, grape, country, cost)
        loc_int = int(input("Where will you store it?\nEnter 1 for Wine fridge,\n2 for Main fridge\n3 for Wine rack or\n4 for On the floor: "))
        if loc_int == 1:
            while True:
                try:
                    fridge_side = input("Left or right wine fridge? ")
                    fridge_side_lower = fridge_side.lower()
                    if fridge_side_lower == "left":
                        location = Location_id.LEFT_FRIDGE
                        break
                    elif fridge_side_lower == "right":
                        location = Location_id.RIGHT_FRIDGE
                        break
                    else:
                        print("Please only enter left or right:")
                except ValueError:
                    print("Please enter left or right")
            waiting_case_1 = False
        elif loc_int == 2:
            location = Location_id.MAIN_FRIDGE
            waiting_case_1 = False
        elif loc_int == 3:
            location = Location_id.WINE_RACK
            waiting_case_1 = False
        elif loc_int == 4:
            location = Location_id.FLOOR
            waiting_case_1 = False
        else:
            print("Please enter a valid location number")

    add_wine_to_db(conn, location.name, new_wine)

def add_wine_to_db(conn, location, wine: tuple) -> None:
    with conn:
        conn.execute("INSERT INTO wines (name, grape, year, region, price, location_id) VALUES (?, ?, ?, ?, ?, ?)", (*wine, location,))

def initialise(conn) -> None:
    with conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS
wines(wine_id INTEGER PRIMARY KEY,
name TEXT,
grape TEXT,
year INTEGER,
region TEXT,
price INTEGER,
location_id TEXT,
FOREIGN KEY (location_id) REFERENCES locations(location_id))""")

        conn.execute("""CREATE TABLE IF NOT EXISTS
locations(location_id TEXT PRIMARY KEY,
location_name TEXT)""")

        locations = [
            ('LEFT_FRIDGE', 'Left wine fridge'),
            ('RIGHT_FRIDGE', 'Right wine fridge'),
            ('MAIN_FRIDGE', 'Main kitchen fridge'),
            ('WINE_RACK', 'Wine rack'),
            ('FLOOR', 'The floor'),
        ]
        conn.executemany("INSERT OR IGNORE INTO locations VALUES (?, ?)", locations)

def show_wines(conn) -> None:
    left_fridge = conn.execute("SELECT wine_id, name, grape, year, region, price FROM wines WHERE location_id = 'LEFT_FRIDGE' GROUP BY name ORDER BY wine_id").fetchall()
    right_fridge = conn.execute("SELECT wine_id, name, grape, year, region, price FROM wines WHERE location_id = 'RIGHT_FRIDGE' GROUP BY name ORDER BY wine_id").fetchall()
    main_fridge = conn.execute("SELECT wine_id, name, grape, year, region, price FROM wines WHERE location_id = 'MAIN_FRIDGE' GROUP BY name ORDER BY wine_id").fetchall()
    wine_rack = conn.execute("SELECT wine_id, name, grape, year, region, price FROM wines WHERE location_id = 'WINE_RACK' GROUP BY name ORDER BY wine_id").fetchall()
    floor = conn.execute("SELECT wine_id, name, grape, year, region, price FROM wines WHERE location_id = 'FLOOR' GROUP BY name ORDER BY wine_id").fetchall()

    if not left_fridge and not right_fridge and not main_fridge and not wine_rack and not floor:
        print("There is no wine in the database")
        return

    if left_fridge:
        print("Wines in the Left Wine Fridge:")
        for wine_id, name, grape, year, region, price in left_fridge:
            print(f"  {wine_id}: {name}, {grape}, {year}, {region}, ${price}")
    if right_fridge:
        print("Wines in the Right Wine Fridge:")
        for wine_id, name, grape, year, region, price in right_fridge:
            print(f"  {wine_id}: {name}, {grape}, {year}, {region}, ${price}")
    if main_fridge:
        print("Wines in the Main Kitchen Fridge:")
        for wine_id, name, grape, year, region, price in main_fridge:
            print(f"  {wine_id}: {name}, {grape}, {year}, {region}, ${price}")
    if wine_rack:
        print("Wines in the Wine Rack:")
        for wine_id, name, grape, year, region, price in wine_rack:
            print(f"  {wine_id}: {name}, {grape}, {year}, {region}, ${price}")
    if floor:
        print("Wines on the Floor:")
        for wine_id, name, grape, year, region, price in floor:
            print(f"  {wine_id}: {name}, {grape}, {year}, {region}, ${price}")

def delete_wine(conn) -> None:
    show_wines(conn)
    while True:
        try:
            to_del = int(input("Enter the wine_id for the wine you want to delete: "))
        except ValueError:
            print("Please enter a valid wine id")
            continue

        if to_del == 0:
            print("No wine deleted\n")
            break

        with conn:
            curs = conn.execute("DELETE FROM wines WHERE wine_id = ?", (to_del,))

        if curs.rowcount == 1:
            print("Wine deleted!\n")
            break
        print("The wine_id entered is not valid.")

if __name__ == "__main__":
    main()
