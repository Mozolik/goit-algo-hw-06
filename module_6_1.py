from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    # реалізація класу
    pass


class Phone(Field):
    def __init__(self, value):
        if not isinstance(value, str) or not value.isdigit() or len(value) != 10:
            raise ValueError("Номер телефону має містити рівно 10 цифр")
        super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str):
        phone_value = self.find_phone(phone)
        if phone_value:
            self.phones.remove(phone_value)
        else:
            raise ValueError("Номер телефону не знайдено")

    def edit_phone(self, phone_old: str, phone_new: str):
        phone = self.find_phone(phone_old)
        if not phone:
            raise ValueError("Номер телефону не знайдено")

        new_phone_value = Phone(phone_new)

        index = self.phones.index(phone)
        self.phones[index] = new_phone_value

    def find_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name) 

    def delete(self, name):
        self.data.pop(name)
	
    def __str__(self):
        return '\n'.join(str(record) for record in self.data.values())  

