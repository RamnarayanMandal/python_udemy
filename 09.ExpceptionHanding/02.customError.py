def brew_chai(flavor):
    if flavor not in ["masala","ginger","elaichai"]:
        raise ValueError("Unsopport chai............")
    print(f"brewing {flavor} chai..........")


brew_chai("mint")