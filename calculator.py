class Calculator:
    """Простой калькулятор с ошибками"""
    
    def __init__(self):
        self.result = 0
        # ОШИБКА: присваивание несовместимых типов
        self.result = "not a number"
    
    def divide(self, a, b):
        """Делит два числа"""
        # ОШИБКА: деление на ноль без проверки
        return a / b
    
    def get_item(self, items, index):
        """Получает элемент из списка"""
        # ОШИБКА: нет проверки границ массива
        return items[index]
    
    def process_dict(self, data):
        """Обрабатывает словарь"""
        # ОШИБКА: обращение к несуществующему ключу
        return data['nonexistent_key']
    
    def multiply(self, a, b):
        # ОШИБКА: неправильная логика - складывает вместо умножения
        return a + b
    
    def recursive_bomb(self, n):
        # ОШИБКА: бесконечная рекурсия без базового случая
        return self.recursive_bomb(n + 1)
    
    def type_error_method(self):
        # ОШИБКА: попытка сложить несовместимые типы
        return "string" + 42
    
    def null_reference(self):
        # ОШИБКА: обращение к None
        obj = None
        return obj.some_method()

if __name__ == "__main__":
    calc = Calculator()
    print(calc.divide(10, 0))  # ZeroDivisionError
    print(calc.get_item([1, 2, 3], 10))  # IndexError
    print(calc.process_dict({}))  # KeyError
    print(calc.type_error_method())  # TypeError
    print(calc.null_reference())  # AttributeError
