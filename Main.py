import StudentContext as sc
import StudentService as ss
import Menu as m

if __name__ == "__main__": 
    file_path = "students_db.json"
    
    context = sc.StudentContext(file_path)  # DAL
    service = ss.StudentService(context)    # BLL
    menu = m.MainMenu(service)          # PL
    
    menu.show()