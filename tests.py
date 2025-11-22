import unittest
from unittest.mock import MagicMock
import StudentService as SS 
import Student as s

class TestStudentService(unittest.TestCase):

    def setUp(self):
        self.mock_context = MagicMock()
        self.service = SS.StudentService(self.mock_context)

    def test_add_student(self):
        existing_student = s.Student("Old", "Man", 1, "1111", "01-01-2000")
        self.mock_context.load_data.return_value = [existing_student]
        
        new_student = s.Student("New", "Guy", 1, "2222", "02-02-2002")

        self.service.add_student(new_student)
        self.mock_context.save_data.assert_called_once()
        
        saved_data = self.mock_context.save_data.call_args[0][0]
        self.assertEqual(len(saved_data), 2)
        self.assertEqual(saved_data[1], new_student)
    
    def test_get_all_students(self):
        mock_list = [s.Student("A", "B", 1, "1", "1-1-1")]
        self.mock_context.load_data.return_value = mock_list

        result = self.service.get_all_students()

        self.assertEqual(result, mock_list)

    def test_get_summer_students(self):
        student_ok = s.Student("Petrov", "Ivan", 3, "5867865867", "15-07-2003")
        student_bad_course = s.Student("Sidorov", "Petro", 2, "5764654876", "15-07-2003")
        student_bad_date = s.Student("Ivanov", "Oleg", 3, "9348857435", "01-01-2003")
        
        self.mock_context.load_data.return_value = [student_ok, student_bad_course, student_bad_date]

        result = self.service.get_summer_students()

        self.assertEqual(len(result), 1) # знайти студента
        self.assertEqual(result[0].surname, "Petrov") # має бути Петров

    def test_promote_student_success(self):
        student = s.Student("Test", "User", 2, "ID_UP", "01-01-2000")
        self.mock_context.load_data.return_value = [student]

        status = self.service.promote_student_by_id("ID_UP")

        self.assertEqual(status, "PROMOTED") # перевірка статуса
        self.assertEqual(student.course, 3)  # перевірка зміни курса
        
        # перевірка чи сервіс дійсно спробував save_data
        self.mock_context.save_data.assert_called_once()

    def test_promote_student_graduated(self):
        student = s.Student("Old", "User", 6, "ID_GRAD", "01-01-2000")
        students_list = [student]
        self.mock_context.load_data.return_value = students_list

        status = self.service.promote_student_by_id("ID_GRAD")

        self.assertEqual(status, "GRADUATED")
        self.assertEqual(len(students_list), 0) # список має стати порожнім
        self.mock_context.save_data.assert_called_once() # має бути збереження

    def test_promote_student_not_found(self):
        self.mock_context.load_data.return_value = [] # порожня база

        status = self.service.promote_student_by_id("FAKE_ID")

        self.assertEqual(status, "NOT_FOUND")
        self.mock_context.save_data.assert_not_called() 

if __name__ == '__main__':
    unittest.main(exit=False)