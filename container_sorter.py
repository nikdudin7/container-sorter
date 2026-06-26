from stack import Stack
from exceptions import NoSolutionError, InvalidDataError

class ContainerSorter:
    """Сортировка контейнеров с товарами по целевым стопкам."""

    def __init__(self, n):
        if not isinstance(n, int) or n < 1 or n > 500:
            raise InvalidDataError(f"N должно быть от 1 до 500, получено: {n}")
        self.n = n
        self.stacks = [Stack() for _ in range(n)]
        self.moves = []

    def load_from_list(self, data):
        """Загрузить начальное состояние стопок из списка."""
        if len(data) != self.n:
            raise InvalidDataError(f"Ожидалось {self.n} стопок, получено: {len(data)}")

        for i, stack_data in enumerate(data):
            self.stacks[i] = Stack()
            for container_type in stack_data:
                if not isinstance(container_type, int):
                    raise InvalidDataError(f"Вид товара должен быть целым числом в стопке {i+1}")
                if container_type < 1 or container_type > self.n:
                    raise InvalidDataError(f"Некорректный вид товара {container_type} в стопке {i+1}")
                self.stacks[i].push(container_type)

    def is_sorted(self):
        """Проверить, все ли контейнеры на своих местах."""
        for i in range(self.n):
            for container_type in self.stacks[i].get_all():
                if container_type != i + 1:
                    return False
        return True

    def sort(self):
        """Алгоритм сортировки."""
        if self.is_sorted():
            return []

        self.moves = []
        max_iterations = 1000000

        for _ in range(max_iterations):
            if self.is_sorted():
                return self.moves

            moved = False

            #Шаг 1:прямое перемещение
            for i in range(self.n):
                if not self.stacks[i].is_empty():
                    top_type = self.stacks[i].peek()
                    target = top_type - 1

                    if target == i:
                        continue

                    if self.stacks[target].is_empty() or self.stacks[target].peek() == top_type:
                        self.stacks[target].push(self.stacks[i].pop())
                        self.moves.append((i + 1, target + 1))
                        moved = True
                        break

            if moved:
                continue

            #Шаг 2:освобождение целевой стопки
            for i in range(self.n):
                if not self.stacks[i].is_empty():
                    top_type = self.stacks[i].peek()
                    target = top_type - 1

                    if target == i:
                        continue

                    if not self.stacks[target].is_empty() and self.stacks[target].peek() != top_type:
                        blocked_top = self.stacks[target].peek()
                        temp_idx = -1

                        for j in range(self.n):
                            if j == target or j == i:
                                continue
                            if self.stacks[j].is_empty() or self.stacks[j].peek() == blocked_top:
                                temp_idx = j
                                break

                        if temp_idx != -1:
                            self.stacks[temp_idx].push(self.stacks[target].pop())
                            self.moves.append((target + 1, temp_idx + 1))
                            moved = True
                            break

            if moved:
                continue

            #Шаг 3:разблокировка
            for i in range(self.n):
                if not self.stacks[i].is_empty():
                    top_type = self.stacks[i].peek()
                    for j in range(self.n):
                        if i == j:
                            continue
                        if self.stacks[j].is_empty() or self.stacks[j].peek() == top_type:
                            self.stacks[j].push(self.stacks[i].pop())
                            self.moves.append((i + 1, j + 1))
                            moved = True
                            break
                    if moved:
                        break

            if not moved:
                raise NoSolutionError("Задача не имеет решения")

        raise NoSolutionError("Превышено максимальное количество итераций")

    def get_moves(self):
        """Получить список перемещений."""
        return self.moves

    def get_stacks_state(self):
        """Получить текущее состояние стопок."""
        return [stack.get_all() for stack in self.stacks]

