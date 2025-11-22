import Student as st

class MainMenu:
    def __init__(self, service):
        self.service = service # посилання BLL

    def show(self):
        while True:
            print("\n==================================")
            print("1. Додати студента")
            print("2. Список всіх студентів")
            print("3. Список студентів 3 курсу, що народилися влітку")
            print("4. Перевести студента на наступний курс")
            print("0. Вихід")
            
            choice = input("Оберіть пункт: ")

            match (choice):
                case "1":
                    self.add_student_ui()
                case "2":
                    self.show_students_ui()
                case "3":
                    self.show_summer_students_ui()
                case "4":
                    self.promote_student_ui()
                case "0":
                    print("Роботу завершено.")
                    break
                case _:
                    print("Невірний вибір, спробуйте ще раз.")

    def add_student_ui(self):
        print("\n--- Додавання студента ---")
        surname = input("Прізвище: ")
        name = input("Ім'я: ")
        
        while True:
            try:
                course = int(input("Курс (число): "))
                break
            except ValueError:
                print("Будь ласка, введіть число.")

        student_id = input("Студентський квиток: ")
        birth_date = input("Дата народження (ДД-ММ-РРРР): ")

        new_student = st.Student(surname, name, course, student_id, birth_date)
        self.service.add_student(new_student)
        print("Студента успішно додано та збережено!")

    def show_students_ui(self):
        students = self.service.get_all_students()
        print("\n--- Список всіх студентів ---")
        if not students:
            print("Список порожній.")
        for s in students:
            print(s)

    def show_summer_students_ui(self):
        print("\n--- Студенти (3 курс, д.н. влітку) ---")
        found_students = self.service.get_summer_students()
        
        if not found_students:
            print("Таких студентів не знайдено.")
        else:
            print(f"Знайдено студентів: {len(found_students)}")
            for s in found_students:
                print(s)
    
    def promote_student_ui(self):
        print("\n--- Переведення конкретного студента ---")
        target_id = input("Введіть номер студентського квитка: ")
        
        result = self.service.promote_student_by_id(target_id)

        if result == "NOT_FOUND":
            print(f"Помилка: Студента з квитком '{target_id}' не знайдено.")
        elif result == "PROMOTED":
            print(f"Успіх! Студента переведено на наступний курс.")
        elif result == "GRADUATED":
            print(f"Вітаємо! Студент закінчив 6 курс і успішно випустився (видалений зі списку).")