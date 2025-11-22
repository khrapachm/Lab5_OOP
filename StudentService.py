from datetime import datetime

class StudentService:
    def __init__(self, context):
        self.context = context # шар DAL

    def add_student(self, student):
        students = self.context.load_data()
        students.append(student)
        self.context.save_data(students)

    def get_all_students(self):
        return self.context.load_data()

    def get_summer_students(self):
        all_students = self.context.load_data()
        result = []

        for student in all_students:
            if student.course != 3:
                continue
            try:
                b_date = datetime.strptime(student.birth_date, "%d-%m-%Y")
                month = b_date.month
                
                if month in [6, 7, 8]:
                    result.append(student)
            except ValueError:
                print(f"[BLL] Некоректна дата у студента {student.surname}")
        
        return result
    def promote_student_by_id(self, target_id):
        students = self.context.load_data()
        student_to_update = None
        for s in students:
            if s.student_id == target_id:
                student_to_update = s
                break
        
        if student_to_update is None:
            return "NOT_FOUND" 

        if student_to_update.course < 6:
            student_to_update.course += 1
            self.context.save_data(students) 
            return "PROMOTED"
        else:
            students.remove(student_to_update)
            self.context.save_data(students)
            return "GRADUATED"