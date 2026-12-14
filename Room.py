class Room:
    def __init__(self, roomCode):
        self._roomCode = roomCode

    def __str__(self):
        return f"Room : {self.roomCode}"

    @property
    def roomCode(self):
        return self._roomCode

    @roomCode.setter
    def roomCode(self, value):
        self._roomCode = value
