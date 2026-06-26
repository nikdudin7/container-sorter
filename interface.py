from container_sorter import ContainerSorter
from exceptions import ContainerError, InvalidInputError, NoSolutionError

class UserInterface:
    """Управление взаимодействием с пользователем."""

    def __init__(self):
        self.sorter = None

    def show_menu(self):
        """Вывести главное меню."""
        print("\n" + "=" * 50)
        print("   ПРОГРАММА СОРТИРОВКИ КОНТЕЙНЕРОВ (Задание 13)")
        print("=" * 50)
        print("  1. Ввести данные и запустить сортировку")
        print("  2. Информация о программе")
        print("  3. Выход")
        print("=" * 50)

    def get_n(self):
        """Получить и проверить количество видов товаров N."""
        while True:
            try:
                user_input = input("\nВведите количество видов товаров N (1-500): ").strip()
                if not user_input:
                    raise InvalidInputError("Ввод не может быть пустым")
                n = int(user_input)
                if n < 1 or n > 500:
                    raise InvalidInputError(f"Число должно быть от 1 до 500. Вы ввели: {n}")
                return n
            except ValueError:
                print("Ошибка: введите целое число")
            except InvalidInputError as e:
                print(f"Ошибка: {e}")
            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                exit(0)

    def get_stack_data(self, stack_number, n):
        """Получить и проверить данные для одной стопки."""
        while True:
            try:
                user_input = input(f"  Стопка {stack_number} (формат: k тип1 тип2 ... типk): ").strip()
                if not user_input:
                    raise InvalidInputError("Ввод не может быть пустым")
                parts = user_input.split()
                k = int(parts[0])
                if k < 0:
                    raise InvalidInputError("Количество контейнеров не может быть отрицательным")
                if k > 0:
                    if len(parts) < k + 1:
                        raise InvalidInputError(f"Указано {k} контейнеров, но введено меньше типов")
                    containers = [int(x) for x in parts[1:k+1]]
                    for c in containers:
                        if c < 1 or c > n:
                            raise InvalidInputError(f"Тип товара должен быть от 1 до {n}. Получено: {c}")
                else:
                    containers = []
                return containers
            except ValueError:
                print("Ошибка: введите числа через пробел")
            except InvalidInputError as e:
                print(f"Ошибка: {e}")
            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                exit(0)

    def display_result(self, moves):
        """Вывести результаты сортировки."""
        print("\n" + "-" * 50)
        if not moves:
            print("Контейнеры уже правильно размещены по стопкам.")
        else:
            print(f"Последовательность действий автопогрузчика ({len(moves)} операций):")
            for i, (from_stack, to_stack) in enumerate(moves, 1):
                print(f"  {i:3}. Из стопки {from_stack} -> в стопку {to_stack}")
        print("-" * 50)

    def display_info(self):
        """Вывести информацию о программе."""
        print("\n" + "=" * 50)
        print("   ИНФОРМАЦИЯ О ПРОГРАММЕ")
        print("=" * 50)
        print("  Программа сортировки контейнеров по видам товаров.")
        print("  Использует стек на связном списке (собственная реализация).")
        print("=" * 50)

    def run(self):
        """Запустить главный цикл программы."""
        print("\nДобро пожаловать в программу сортировки контейнеров!\n")
        while True:
            try:
                self.show_menu()
                choice = input("\nВыберите пункт меню (1-3): ").strip()

                if choice == '1':
                    self._handle_keyboard_input()
                elif choice == '2':
                    self.display_info()
                elif choice == '3':
                    print("\nДо свидания!\n")
                    break
                else:
                    print("Ошибка: введите число от 1 до 3")

            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем.\n")
                break
            except Exception as e:
                print(f"\nНепредвиденная ошибка: {e}")

    def _handle_keyboard_input(self):
        """Обработать ввод данных с клавиатуры."""
        try:
            n = self.get_n()
            self.sorter = ContainerSorter(n)
            data = []
            print(f"\nВведите данные для {n} стопок:")
            for i in range(1, n + 1):
                data.append(self.get_stack_data(i, n))

            self.sorter.load_from_list(data)
            print("\nНачальное состояние стопок:")
            for i, stack in enumerate(self.sorter.get_stacks_state(), 1):
                print(f"  Стопка {i}: {stack if stack else '[пусто]'}")

            moves = self.sorter.sort()
            self.display_result(moves)
        except NoSolutionError:
            print("\n0. Задача не имеет решения!")
        except ContainerError as e:
            print(f"\nОшибка: {e}")

