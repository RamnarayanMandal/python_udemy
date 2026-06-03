class InvaliedChaiError(Exception):pass

def bill(flavor,cups):
    menu = {
        "masala":20,
        "ginger":40
    }

    try:
        if flavor not in menu:
            raise InvaliedChaiError("That chi is not availble")
        if not isinstance(cups,int):
            raise TypeError("Number of cups must be an intger")
        
        total = menu[flavor]*cups

        print(f"Your bill for {cups} cups of {flavor} chai: rupees {total}")


    except Exception as e:
        print("Error",e)

    finally:
        print("Thank you for visiting chai and code !")

bill("mint",2)
bill("masala","threre")
bill("ginger",10)

