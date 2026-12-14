class Building:
    def __init__(self, buildingCode):
        self._buildingCode = buildingCode
        self._rooms = []

    def __str__(self):
        return f"Building : {self.buildingCode}"

    @property
    def buildingCode(self):
        return self._buildingCode

    @buildingCode.setter
    def buildingCode(self, value):
        self._buildingCode = value

    def addRoom(self, room):
        self._rooms.append(room)

    def listRooms(self):
        for room in self._rooms:
            print(room)