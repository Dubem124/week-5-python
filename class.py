# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        # Attributes
        self.brand = brand
        self.model = model
        self.battery = battery  # battery percentage

    # Method: check battery
    def check_battery(self):
        return f"{self.model} has {self.battery}% battery left."

    # Method: make a call
    def make_call(self, number):
        if self.battery > 5:
            self.battery -= 5
            return f"Calling {number} from {self.model}..."
        else:
            return f"{self.model} has low battery. Please charge!"

    # Method: charge phone
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        return f"{self.model} charged to {self.battery}%."


# Child class (Inheritance + Polymorphism)
class AdvancedSmartphone(Smartphone):
    def __init__(self, brand, model, battery, storage, camera_quality):
        # Inherit from Smartphone
        super().__init__(brand, model, battery)
        self.storage = storage
        self.camera_quality = camera_quality

    # New method: take a photo
    def take_photo(self):
        if self.battery > 10:
            self.battery -= 10
            return f"{self.model} takes a {self.camera_quality} photo!"
        else:
            return f"Not enough battery to take a photo."

    # Overridden method (Polymorphism)
    def make_call(self, number):
        if self.battery > 3:
            self.battery -= 3  # Uses less battery (better efficiency)
            return f"Video calling {number} using {self.model}!"
        else:
            return f"{self.model} has no battery to make a video call."


# ----------------------------
# Example usage
# ----------------------------
phone1 = Smartphone("Nokia", "3310", 50)
print(phone1.check_battery())
print(phone1.make_call("123456789"))
print(phone1.charge(20))

print("----")

phone2 = AdvancedSmartphone("Apple", "iPhone 15", 80, "512GB", "48MP")
print(phone2.check_battery())
print(phone2.take_photo())
print(phone2.make_call("987654321"))
