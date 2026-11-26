class Resident:
    def __init__(self, name, flat, fee, status):
        self.name = name
        self.flat = flat
        self.fee = fee
        self.status = status

    def display(self):
        print("Name:", self.name)
        print("Flat Number:", self.flat)
        print("Maintenance Fee:", self.fee)
        print("Status:", self.status)
        print("-------------------")


class Society:
    def __init__(self):
        self.residents = []

    def add_resident(self, resident):
        self.residents.append(resident)

    def display_all(self):
        for resident in self.residents:
            resident.display()


society = Society()

n = int(input("Enter number of residents: "))

for i in range(n):
    print("\nEnter details of resident", i + 1)
    name = input("Enter resident name: ")
    flat = input("Enter flat number: ")
    fee = float(input("Enter maintenance fee: "))
    status = input("Enter status (Paid/Pending): ")

    resident = Resident(name, flat, fee, status)
    society.add_resident(resident)

print("\nMaintenance Details")
society.display_all()
