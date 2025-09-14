class Case:
    def __init__(self, id, name, step_desc, expected_result):
        self.id = id
        self.name = name
        self.step_desc = step_desc
        self.expected_result = expected_result

    def print_test_case_info(self):
        print(f"ID тест-кейса:  {self.id}"
              f"\nНазвание: {self.name}"
              f"\nОписание шага: {self.step_desc}"
              f"\nОжидаемый результат: {self.expected_result}")


class ExtendedCase(Case):
    def __init__(self, id, name, step_desc, expected_result, precondition, environment):
        super().__init__(id, name, step_desc, expected_result)
        self.precondition = precondition
        self.environment = environment

    def print_test_case_info(self):
        super().print_test_case_info()
        print(f"\nПредусловие: {self.precondition}")
        print(f"Окружение: {self.environment}")


case = ExtendedCase('1', 'Наличие кнопки Принять', '1. Открыть вкладку приёма документов 2. Проверить наличие кнопки ', 'Кнопка доступна', 'Открыть сервис', 'Яндекс Браузер')
case.print_test_case_info()
