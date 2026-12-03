import copy


# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0
        self.destination = destination
        # use the setters so the validation runs
        self.description = description
        self.weight = weight
        self.__delivery_fee = delivery_fee

    @property
    def tracking_code(self):
        # read only: there is no setter
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value is not None and value.strip() != "":
            self.__description = value
        else:
            print("Invalid description, old value kept.")

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Invalid weight, old value kept.")

    @property
    def delivery_fee(self):
        # public getter, private setter (we only change it inside the class)
        return self.__delivery_fee

    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def print_shipment(self):
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight)
        print("Delivery Fee:", self.delivery_fee)
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost)
        print("-----------------------")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find(self, code):
        for s in self.__shipments:
            if s is not None and s.tracking_code == code:
                return s
        return None


# main
def main():
    # a. create the center
    center = DeliveryCenter()

    # b. read 3 shipments
    for i in range(3):
        print(f"Shipment {i + 1}:")
        code = input("Tracking code: ")
        desc = input("Description: ")
        weight = float(input("Weight: "))
        fee = float(input("Delivery fee: "))
        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building number: "))

        # c. create the shipment and add it
        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, desc, weight, fee, address)
        if not center.add_shipment(shipment):
            print("Delivery center is full.")

    # d. print the three using the indexer
    print("\nAll shipments:")
    for i in range(3):
        s = center[i]
        if s is not None:
            s.print_shipment()

    # e + f. search by tracking code
    code = input("Enter a tracking code to search: ")
    found = center.find(code)
    if found is not None:
        found.print_shipment()
    else:
        print("Shipment not found")

    # g. copy behavior of DeliveryAddress
    a1 = DeliveryAddress("Cairo", "Tahrir", 10)
    a2 = copy.copy(a1)
    a2.city = "Alexandria"
    a2.street = "Corniche"
    a2.building_number = 25
    print("\nOriginal address:", a1.get_full_address())
    print("Copied address (modified):", a2.get_full_address())


main()
