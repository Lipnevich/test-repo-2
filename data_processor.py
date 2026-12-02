import json

class DataProcessor:
    """Процессор данных с ошибками"""
    
    def __init__(self):
        self.data = []
    
    def load_json(self, filename):
        """Загружает JSON файл"""
        # ОШИБКА: файл не закрывается, нет обработки исключений
        file = open(filename, 'r')
        data = json.load(file)
        return data
    
    def find_by_id(self, items, id):
        """Ищет элемент по ID"""
        # ОШИБКА: возвращает None, если не найдено
        for item in items:
            if item['id'] == id:
                return item
        # Если не найдено, возвращается None неявно
    
    def merge_lists(self, list1, list2):
        """Объединяет два списка"""
        # ОШИБКА: модифицирует оригинальный список
        list1.extend(list2)
        return list1
