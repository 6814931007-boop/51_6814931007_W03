class Subject:
    def __init__(self, subjectCode, subjectName, subjectUnit):
        self._subjectCode = subjectCode
        self._subjectName = subjectName
        self._subjectUnit = subjectUnit

    def __str__(self):
        return f"{self.subjectCode}, {self.subjectName}, {self.subjectUnit} หน่วยกิต"

    @property
    def subjectCode(self):
        return self._subjectCode

    @subjectCode.setter
    def subjectCode(self, value):
        self._subjectCode = value

    @property
    def subjectName(self):
        return self._subjectName

    @subjectName.setter
    def subjectName(self, value):
        self._subjectName = value

    @property
    def subjectUnit(self):
        return self._subjectUnit

    @subjectUnit.setter
    def subjectUnit(self, value):
        self._subjectUnit = value
