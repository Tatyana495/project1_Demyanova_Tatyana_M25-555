from typing import Callable  # stdlib

from .constants import ROOMS  # local


def describe_current_room(game_state):
    current_room = game_state['current_room']
    room_info = ROOMS[current_room]

    # Выводим название комнаты в верхнем регистре
    print(f"== {current_room.upper()} ==")

    # Описание комнаты
    print(room_info['description'])

    # Список видимых предметов
    items = room_info['items']
    if items:
        print("Заметные предметы:")
        for item in items:
            print("-", item)

    # Доступные выходы
    exits = room_info['exits']
    print("Выходы:")
    for direction, next_room in exits.items():
        print(f"- {direction.capitalize()}: {next_room}")

    # Сообщение о наличии загадки
    puzzle = room_info['puzzle']
    if puzzle:
        print("Кажется, здесь есть загадка (используйте команду solve).")


def solve_puzzle(
    game_state: dict, input_fn: Callable[[str], str] = input
        ) -> None:
    # <-- добавили определение current_room
    current_room = game_state.get('current_room')
    room_info = ROOMS.get(current_room, {})
    puzzle = room_info.get('puzzle')

    if not puzzle:
        print('Загадок здесь нет.')
        return

    question, right_answer = puzzle
    print(question)
    answer = input_fn('Ваш ответ: ').strip().lower()
    right_norm = str(right_answer).strip().lower()

    if answer == right_norm:
        print('Ваш ответ верен!')
    # Убираем загадку, чтобы её нельзя было решить дважды
        ROOMS[current_room]['puzzle'] = None

    # Добавляем награду игроку
        reward = f"жетон_загадки:{current_room}"
        game_state.setdefault('inventory', []).append(reward)
        print(f"Вы получили награду: {reward}")
    else:
        print('Неверно. Попробуйте снова.')


def show_help():
    print("\nДоступные команды:")
    print("  go <direction>  - перейти в направлении (north/south/east/west)")
    print("  look            - осмотреть текущую комнату")
    print("  take <item>     - поднять предмет")
    print("  use <item>      - использовать предмет из инвентаря")
    print("  inventory       - показать инвентарь")
    print("  solve           - попытаться решить загадку в комнате")
    print("  quit            - выйти из игры")
    print("  help            - показать это сообщение")


def _norm(s) -> str:
    return " ".join(str(s).strip().lower().split())


def attempt_open_treasure(
        game_state: dict, input_fn: Callable[[str], str] = input
        ) -> None:
    """
    Пытается открыть сундук с сокровищами и завершить игру победой.

    Условия победы:
      - Игрок находится в 'treasure_room'
      - В комнате есть 'treasure chest'
      - ИЛИ у игрока есть 'treasure_key' (ключ подходит сразу),
        ИЛИ игрок успешно решает загадку, защищающую сундук/дверь.

    Аргументы:
      game_state: {
        'current_room': str,
        'inventory': list[str],
        ... (могут быть и другие поля: 'won', 'message', etc)
      }
      input_fn: функция для ввода (по умолчанию builtin input), удобно
     для автотестов
    """
    # Достаём необходимый инвентарь
    rooms = globals().get("ROOMS", {})
    current_room = game_state.get('current_room')
    inventory = game_state.setdefault('inventory', [])

    # Проверка места действия
    if current_room != "treasure_room":
        print("Вы не в сокровищнице. Сначала доберитесь до treasure_room.")
        return

    room_info = rooms.get("treasure_room", {})
    items = room_info.get("items", [])

    # Проверяем наличие сундука
    if "treasure chest" not in items:
        # Сундука уже нет — вероятно, он вскрыт ранее
        if game_state.get("won"):
            print("Сундук уже открыт. Вы уже победили!")
        else:
            print("Похоже, сундук отсутствует. Здесь нечего открывать.")
        return

    # Быстрая победа: есть ключ у игрока
    if "treasure_key" in inventory:
        _win_finalize(game_state, rooms)
        return

    # Ключа нет — пробуем взлом через загадку комнаты (если она ещё есть)
    puzzle = room_info.get("puzzle")
    if not puzzle:
        print("Сундук заперт, а подсказок больше нет. Без ключа не открыть.")
        return

    # puzzle ожидается как кортеж (question, answer)
    if not (isinstance(puzzle, (tuple, list)) and len(puzzle) >= 2):
        print("Загадка оформлена некорректно. Нельзя взломать сундук.")
        return

    question, right_answer = puzzle[0], puzzle[1]
    print(question)
    user_answer = input_fn("Ваш ответ: ")
    if _norm(user_answer) == _norm(right_answer):
        print("Код верный! Замки щёлкнули…")
        # Убираем загадку, чтобы нельзя было повторить
        rooms["treasure_room"]["puzzle"] = None
        _win_finalize(game_state, rooms)
    else:
        print("Неверно. Сундук остаётся закрытым.")
        return


def _win_finalize(game_state: dict, rooms: dict) -> None:
    """Оформляет победу: открывает сундук, даёт сокровища, помечает победу."""
    # Убираем сундук из комнаты
    tr = rooms.get("treasure_room", {})
    if "items" in tr and "treasure chest" in tr["items"]:
        tr["items"].remove("treasure chest")

    # Выдаём награду игроку
    inv = game_state.setdefault("inventory", [])
    if "treasure" not in inv:
        inv.append("treasure")

    # Флаг победы
    game_state["won"] = True

    # Сообщения игроку
    print("Вы открыли сундук и нашли сокровища! 🎉")
    print("Поздравляем! Вы победили.")
