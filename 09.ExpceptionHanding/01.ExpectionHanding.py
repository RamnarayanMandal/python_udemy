emp = ["ram","shyam","mohan"]

try:
    print(emp[3])
except IndexError:
    print("that value is not don't exsting" )

print("Hello babu")


def procees_order(item,quantity):
    try:
        price = {"masala":20}[item]
        cost = price * float(quantity)
        print(f"total cost is {cost}")

    except KeyError:
        print("sorry  that chai is not on menu")

    except TypeError:
        print("Quanity must be number")

    except ValueError:
         print("Quanity must be number")

procees_order("ginger",2)
procees_order("masala","two")
procees_order("masala",10)
