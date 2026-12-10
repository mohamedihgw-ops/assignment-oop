# Classes
class DeliveryAddress:
    def __init__(self, street: str, city: str, building: str = ""):
        self.street = street
        self.city = city
        self.building = building

    @property
    def street(self) -> str:
        return self._street

    @street.setter
    def street(self, value: str):
        if not value or not value.strip():
            raise ValueError("Street cannot be empty or whitespace.")
        self._street = value.strip()

    @property
    def city(self) -> str:
        return self._city

    @city.setter
    def city(self, value: str):
        if not value or not value.strip():
            raise ValueError("City cannot be empty or whitespace.")
        self._city = value.strip()

    def __str__(self) -> str:
        if self.building and self.building.strip():
            return f"{self.building.strip()}, {self.street}, {self.city}"
        return f"{self.street}, {self.city}"


class Shipment:
    LABEL_WIDTH = 14

    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: str,
        delivery_address: DeliveryAddress,
    ):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    @property
    def tracking_code(self) -> str:
        return self._tracking_code

    @tracking_code.setter
    def tracking_code(self, value: str):
        if not value or not value.strip():
            raise ValueError("TrackingCode cannot be empty or whitespace.")
        self._tracking_code = value.strip()

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str):
        if not value or not value.strip():
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = value.strip()

    @property
    def weight(self) -> float:
        return self._weight

    @weight.setter
    def weight(self, value: float):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = float(value)

    @property
    def delivery_fee(self) -> float:
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value: float):
        if value <= 0:
            raise ValueError("DeliveryFee must be greater than 0.")
        self._delivery_fee = float(value)

    @property
    def destination(self) -> str:
        return self._destination

    @destination.setter
    def destination(self, value: str):
        if not value or not value.strip():
            raise ValueError("Destination cannot be empty or whitespace.")
        self._destination = value.strip()

    @property
    def delivery_address(self) -> DeliveryAddress:
        return self._delivery_address

    @delivery_address.setter
    def delivery_address(self, value: DeliveryAddress):
        if not isinstance(value, DeliveryAddress):
            raise TypeError("DeliveryAddress must be a DeliveryAddress object.")
        self._delivery_address = value

    @property
    def estimated_cost(self) -> float:
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee: float) -> None:
        self.delivery_fee = new_fee

    def print_shipment(self) -> None:
        self._print_line("Tracking Code", self.tracking_code)
        self._print_line("Description", self.description)
        self._print_line("Weight", f"{self._format_num(self.weight)} KG")
        self._print_line("Delivery Fee", f"{self._format_num(self.delivery_fee)} EGP")

    def _print_line(self, label: str, value: str) -> None:
        print(f"{label:<{self.LABEL_WIDTH}}: {value}")

    @staticmethod
    def _format_num(num: float):
        return int(num) if num.is_integer() else num


class StandardShipment(Shipment):
    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: str,
        delivery_address: DeliveryAddress,
    ):
        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination,
            delivery_address,
        )

    def print_shipment(self) -> None:
        print("Standard Shipment\n")
        super().print_shipment()
        self._print_line("Estimated Cost", f"{self._format_num(self.estimated_cost)} EGP")
        print()


class ExpressShipment(Shipment):
    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: str,
        delivery_address: DeliveryAddress,
        extra_fee: float,
    ):
        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination,
            delivery_address,
        )
        self.extra_fee = extra_fee

    @property
    def extra_fee(self) -> float:
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value: float):
        if value < 0:
            raise ValueError("ExtraFee must be greater than or equal to 0.")
        self._extra_fee = float(value)

    @property
    def estimated_cost(self) -> float:
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self) -> None:
        print("Express Shipment\n")
        super().print_shipment()
        self._print_line("Extra Fee", f"{self._format_num(self.extra_fee)} EGP")
        self._print_line("Estimated Cost", f"{self._format_num(self.estimated_cost)} EGP")
        print()


class InternationalShipment(Shipment):
    LABEL_WIDTH = 20

    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: str,
        delivery_address: DeliveryAddress,
        destination_country: str,
        customs_fee: float,
    ):
        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination,
            delivery_address,
        )
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self) -> str:
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value: str):
        if value is None or not str(value).strip():
            raise ValueError("DestinationCountry cannot be null, empty, or whitespace.")
        self._destination_country = value.strip()

    @property
    def customs_fee(self) -> float:
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value: float):
        if value < 0:
            raise ValueError("CustomsFee must be greater than or equal to 0.")
        self._customs_fee = float(value)

    @property
    def estimated_cost(self) -> float:
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self) -> None:
        print("International Shipment\n")
        super().print_shipment()
        self._print_line("Destination Country", self.destination_country)
        self._print_line("Customs Fee", f"{self._format_num(self.customs_fee)} EGP")
        self._print_line("Estimated Cost", f"{self._format_num(self.estimated_cost)} EGP")
        print()


class DeliveryCenter:
    def __init__(self, center_name: str):
        self.center_name = center_name
        self.__shipments = [None] * 20
        self.__count = 0

    @property
    def center_name(self) -> str:
        return self._center_name

    @center_name.setter
    def center_name(self, value: str):
        if not value or not value.strip():
            raise ValueError("CenterName cannot be empty or whitespace.")
        self._center_name = value.strip()

    # Indexer (by index or tracking code)
    def __getitem__(self, key):
        if isinstance(key, int):
            if key < 0 or key >= self.__count:
                raise IndexError("Shipment index out of range.")
            return self.__shipments[key]
        if isinstance(key, str):
            for i in range(self.__count):
                if self.__shipments[i].tracking_code.lower() == key.strip().lower():
                    return self.__shipments[i]
            return None
        raise TypeError("Index must be an integer or tracking code string.")

    def add_shipment(self, shipment: Shipment) -> bool:
        if not isinstance(shipment, Shipment):
            raise TypeError("Only Shipment objects can be added.")
        if self.__count >= 20:
            print("Delivery Center is full (max 20 shipments).")
            return False

        if self[shipment.tracking_code] is not None:
            print("Tracking Code already exists.")
            return False

        self.__shipments[self.__count] = shipment
        self.__count += 1
        print("Shipment Added Successfully.")
        return True

    def remove_shipment(self, tracking_code: str) -> bool:
        for i in range(self.__count):
            if self.__shipments[i].tracking_code.lower() == tracking_code.strip().lower():
                for j in range(i, self.__count - 1):
                    self.__shipments[j] = self.__shipments[j + 1]
                self.__shipments[self.__count - 1] = None
                self.__count -= 1
                return True
        return False

    def print_all_shipments(self) -> None:
        line = "=" * 42
        print(f"\n{line}\nDelivery Center : {self.center_name}\n{line}")
        if self.__count == 0:
            print("No shipments in center.\n")
            return
        for i in range(self.__count):
            self.__shipments[i].print_shipment()
            if i < self.__count - 1:
                print("-" * 42 + "\n")


# main
def main():
    # Console Application Code
    try:
        # 1 & 2. Create DeliveryCenter and read center name
        print("Enter Delivery Center Name:")
        center_name = input()
        center = DeliveryCenter(center_name)

        # 3 & 6. Create StandardShipment and read data
        print("\n--- Enter Standard Shipment Details ---")
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = float(input("Weight (KG): "))
        fee = float(input("Delivery Fee: "))
        dest = input("Destination: ")
        street = input("Street: ")
        city = input("City: ")
        standard = StandardShipment(code, desc, weight, fee, dest, DeliveryAddress(street, city))

        # 4 & 6. Create ExpressShipment and read data
        print("\n--- Enter Express Shipment Details ---")
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = float(input("Weight (KG): "))
        fee = float(input("Delivery Fee: "))
        dest = input("Destination: ")
        street = input("Street: ")
        city = input("City: ")
        extra_fee = float(input("Extra Fee: "))
        express = ExpressShipment(code, desc, weight, fee, dest, DeliveryAddress(street, city), extra_fee)

        # 5 & 6. Create InternationalShipment and read data
        print("\n--- Enter International Shipment Details ---")
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = float(input("Weight (KG): "))
        fee = float(input("Delivery Fee: "))
        dest = input("Destination: ")
        street = input("Street: ")
        city = input("City: ")
        dest_country = input("Destination Country: ")
        customs_fee = float(input("Customs Fee: "))
        international = InternationalShipment(
            code, desc, weight, fee, dest, DeliveryAddress(street, city), dest_country, customs_fee
        )

        print()

        # 7. Add shipments to the delivery center
        center.add_shipment(standard)
        center.add_shipment(express)
        center.add_shipment(international)

        # 8. Print all shipments
        center.print_all_shipments()

        # 9. Search for a shipment using existing tracking code
        search_code = input("Enter Tracking Code to search: ")
        found_shipment = center[search_code]
        if found_shipment is not None:
            print("\nShipment Found:")
            found_shipment.print_shipment()
        else:
            print("Shipment not found.\n")

        # 10. Remove one shipment using its tracking code
        remove_code = input("Enter Tracking Code to remove: ")
        if center.remove_shipment(remove_code):
            print("Shipment Removed Successfully.")
        else:
            print("Shipment not found.")

        # 11. Print the remaining shipments
        center.print_all_shipments()

    except (ValueError, TypeError, IndexError) as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
