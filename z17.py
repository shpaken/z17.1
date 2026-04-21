class Restaurant:
    def __init__(self, r, c):
        self.restaurant_name = r
        self.cuisine_type = c

    def describe_restaurant(self):
        print("название")
        print(self.restaurant_name)
        print("тип")
        print(self.cuisine_type)

    def open_restaurant(self):
        print("открыт")

class IceCreamStand(Restaurant):
    def __init__(self, r, c, f):
        super().__init__(r, c)
        self.flavors = f

    def show(self):
        for i in self.flavors:
            print(i)

i = IceCreamStand("сладость", "кафе", ["шоколадное", "ванильное", "клубничное"])
i.show()

class IceCreamStand(Restaurant):
    def __init__(self, r, c, f, loc, time):
        super().__init__(r, c)
        self.flavors = f
        self.location = loc
        self.working_hours = time
        self.stick = []
        self.soft = []

    def show(self):
        for i in self.flavors:
            print(i)

    def add(self, f):
        self.flavors.append(f)

    def remove(self, f):
        if f in self.flavors:
            self.flavors.remove(f)

    def check(self, f):
        if f in self.flavors:
            print("есть")
        else:
            print("нет")

    def add_stick(self, f):
        self.stick.append(f)

    def add_soft(self, f):
        self.soft.append(f)

    def show_stick(self):
        for i in self.stick:
            print(i)

    def show_soft(self):
        for i in self.soft:
            print(i)

i2 = IceCreamStand("сладость", "кафе", ["шоколадное", "ванильное"], "центр", "10-22")
i2.add("клубничное")
i2.remove("ванильное")
i2.check("шоколадное")
i2.add_stick("эскимо")
i2.add_soft("пломбир")
i2.show_stick()
i2.show_soft()