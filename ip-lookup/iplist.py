class iplist:
    def __init__(self):
        self._list = []

    def append(self, ip, id):
        print(f"append {ip}")
        self._list.append([ip, id])

    def print(self):
        for value in self._list:
            print(f"{value}, ")

    def get(self):
        return self._list
