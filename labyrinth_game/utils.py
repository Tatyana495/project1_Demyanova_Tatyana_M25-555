# ruff: noqa: I001
import sys
import math

from typing import Callable, List  # stdlib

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


"""def show_help():
    print("\nДоступные команды:")
    print("  go <direction>  - перейти в направлении (north/south/east/west)")
    print("  look            - осмотреть текущую комнату")
    print("  take <item>     - поднять предмет")
    print("  use <item>      - использовать предмет из инвентаря")
    print("  inventory       - показать инвентарь")
    print("  solve           - попытаться решить загадку в комнате")
    print("  quit            - выйти из игры")
    print('take torch        - зажечь факел')
    print('take sword        - добавить уверенности')
    print('use bronze box    - открыть шкатулку')
    print("  help            - показать это сообщение")
"""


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
    sys.exit('Спасибо за игру!')


def pseudo_random(seed: int, modulo: int) -> int:
    """
    Детерминированный генератор псевдослучайных чисел на основе синуса.
    Возвращает целое в диапазоне [0, modulo).
    """
    if modulo <= 0:
        raise ValueError("modulo должно быть положительным целым числом")

    x = math.sin(seed * 12.9898) * 43758.5453
    frac = x - math.floor(x)
    return int(frac * modulo)


def trigger_trap(game_state: dict) -> None:
    """
    Имитация срабатывания ловушки:
      - Если инвентарь не пуст: случайно теряется один предмет.
      - Если инвентарь пуст: есть шанс мгновенного поражения.
    """
    print("Ловушка активирована! Пол стал дрожать...")

    inventory: List[str] = game_state.setdefault("player_inventory", [])
    seed = int(game_state.get("steps_taken", 0))

    if inventory:
        idx = pseudo_random(seed=seed, modulo=len(inventory))
        lost_item = inventory.pop(idx)
        print(f"Вы потеряли предмет: {lost_item!r}.")
    else:
        roll = pseudo_random(seed=seed, modulo=10)  # 0..9
        if roll < 3:
            print("Ловушка сработала фатально. Вы проиграли.")
            game_state["game_over"] = True
        else:
            print("Вам повезло — вы уцелели!")


def random_event(game_state: dict) -> None:
    """
    Небольшие случайные события, вызываются
    после каждого успешного перемещения.
    Вероятность срабатывания ≈ 1/10. Сценарии:
      0 — находка монетки ('coin') в текущей комнате;
      1 — испуг (если есть 'sword', «отпугнули существо»);
      2 — ловушка (только в 'trap_room' без 'torch' → trigger_trap()).
    """
    steps = int(game_state.get("steps_taken", 0))
    current = game_state.get("current_room")
    inventory: List[str] = game_state.setdefault("player_inventory", [])

    # Событие с вероятностью ~1/10
    if pseudo_random(steps, 10) != 0:
        return

    which = pseudo_random(steps + 1, 3)

    if which == 0:
        # Находка монетки
        room_items = ROOMS.get(current, {}).setdefault("items", [])
        room_items.append("coin")
        print("На полу блеснула монетка. Здесь появилось что-то: 'coin'.")
    elif which == 1:
        # Испуг
        print("Вы слышите шорох в темноте. По спине пробегает холодок…")
        if "sword" in inventory:
            print("Вы крепче сжимаете меч — существо отступает во тьму.")
    else:
        # Ловушка
        if current == "trap_room" and "torch" not in inventory:
            print("Опасность! В комнате без света небезопасно.")
            trigger_trap(game_state)
