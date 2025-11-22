import json
import os
import Student as st

class StudentContext:
    def __init__(self, file_path):
        self.file_path = file_path

    def save_data(self, students):
        # серіалізація
        try:
            data_to_save = [s.to_dict() for s in students]
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data_to_save, f, ensure_ascii=False, indent=4)
            return True
        except Exception as e:
            print(f"[DAL] Не вдалося зберегти файл: {e}")
            return False

    def load_data(self):
        # десеріалізація
        if not os.path.exists(self.file_path):
            return []
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data_loaded = json.load(f)
                return [st.Student.from_dict(item) for item in data_loaded]
        except Exception as e:
            print(f"[DAL] Не вдалося прочитати файл: {e}")
            return []