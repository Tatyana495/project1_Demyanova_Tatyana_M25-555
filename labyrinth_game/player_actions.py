from .constants import ROOMS
from .utils import attempt_open_treasure, describe_current_room, random_event


def show_inventory(game_state):
    inventory = game_state['player_inventory']
    if inventory:
        print("Ваш инвентарь содержит:")
        for item in inventory:
            print("-", item)
    else:
        print("Инвентарь пуст.")


def get_input(prompt="> "):
    try:
        cmd = input(prompt)
        # Нужно сразу обрезать пробелы; пустую строку вернём как пустую —
        # процессор команд должен уметь это игнорировать.
        return "" if cmd is None else cmd.strip()
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"


def move_player(game_state, direction: str):
    if not direction:
        print("Укажите направление: go <north|south|east|west>")
        return

    direction = direction.strip().lower()

    current_room_name = game_state.get('current_room')

    room_info = ROOMS.get(current_room_name, {})
    exits = room_info.get('exits', {})
    if direction not in exits:
        print("Нельзя пойти в этом направлении.")
        return
    next_room_name = exits[direction]
    # Проверка доступа в treasure_room по ключу 'rusty_key'
    if next_room_name == 'treasure_room':
        inventory = game_state.get('player_inventory', [])
        if 'rusty_key' in inventory:
            print("Вы используете найденный ключ, "
                  "чтобы открыть путь в комнату сокровищ.")
        else:
            print("Дверь заперта. Нужен ключ, чтобы пройти дальше.")
            return
    game_state['current_room'] = next_room_name
    game_state['steps_taken'] = game_state.get('steps_taken', 0) + 1

    describe_current_room(game_state)

    random_event(game_state)


def take_item(game_state, raw_name: str) -> None:
    """
    Поднять предмет из текущей комнаты и поместить в инвентарь.
    Поддерживает ввод вида: take <item>.
    """
    if not raw_name:
        print("Укажите предмет: take <item>")
        return

    name = raw_name.strip()
    if name.startswith("<") and name.endswith(">"):
        name = name[1:-1].strip()
    name_l = name.lower()

    # текущая комната и предметы в ней
    current_room = game_state.get("current_room")
    room_info = ROOMS.get(current_room, {})
    items = room_info.get("items", [])

    # нельзя поднимать сундук
    if name_l in ("treasure_chest", "treasure chest"):
        print("Вы не можете поднять сундук, он слишком тяжелый.")
        return

    lookup = {it.lower(): it for it in items}
    if name_l not in lookup:
        print("Здесь нет такого предмета.")
        return

    real_name = lookup[name_l]

    # переносим предмет в инвентарь
    items.remove(real_name)
    inv = game_state.setdefault("player_inventory", [])
    inv.append(real_name)
    print(f"Вы подняли: {real_name}")


def use_item(game_state, item_name):
    room = game_state.get('current_room')
    inv = game_state.get('player_inventory', [])

    if item_name not in inv:
        print('У вас нет такого предмета.')
        return

    if item_name == 'torch':
        print('Стало светлее!')
    elif item_name == 'sword':
        print('Вы почувствовали себя увереннее!')
    elif item_name == 'bronze box':
        print('Шкатулка открыта!')
        key_name = 'rusty_key'
        if key_name not in inv:
            inv.append(key_name)
            print(f'В инвентарь добавлен {key_name}')
        else:
            print('Внутри пусто!')
    elif item_name == 'treasure_key' and room == 'treasure_room':
        # Используем ключ на сундуке → победа
        print('Вы используете ключ от сокровищницы...')
        attempt_open_treasure(game_state)
    else:
        print('Игрок не знает, как это использовать!')
