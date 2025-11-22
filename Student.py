class Student:
    def __init__(self, surname, name, course, student_id, birth_date):
        self.surname = surname
        self.name = name
        self.course = int(course)
        self.student_id = student_id
        self.birth_date = birth_date

    def to_dict(self):
        return {
            "surname": self.surname,
            "name": self.name,
            "course": self.course,
            "student_id": self.student_id,
            "birth_date": self.birth_date,
        }

    @staticmethod
    def from_dict(data):
        return Student(
            data["surname"],
            data["name"],
            data["course"],
            data["student_id"],
            data["birth_date"]
        )

    def __str__(self):
        return f"{self.surname} {self.name}, {self.course} курс, ID квитка: {self.student_id}, Д.Н.: {self.birth_date}"