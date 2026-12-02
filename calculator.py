class Calculator:
    """Простой калькулятор с ошибками"""
    
    def __init__(self):
        self.result = 0
    
    def divide(self, a, b):
        """Делит два числа"""
        # ОШИБКА: нет проверки деления на ноль
        return a / b
    
    def get_item(self, items, index):
        """Получает элемент из списка"""
        # ОШИБКА: нет проверки границ массива
        return items[index]
    
    def process_dict(self, data):
        """Обрабатывает словарь"""
        # ОШИБКА: обращение к несуществующему ключу
        return data['nonexistent_key']

if __name__ == "__main__":
    calc = Calculator()
    print(calc.divide(10, 0))  # Вызовет ошибку
    print(calc.get_item([1, 2, 3], 10))  # Вызовет ошибку
    print(calc.process_dict({}))  # Вызовет ошибку
