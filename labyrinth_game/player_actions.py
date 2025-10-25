from .constants import ROOMS
from .utils import attempt_open_treasure, describe_current_room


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


def move_player(game_state, direction):
    current_room_name = game_state['current_room']
    room_info = ROOMS[current_room_name]
    exits = room_info.get('exits', {})
    if direction in exits:
        game_state['current_room'] = exits[direction]
        game_state['steps_taken'] = game_state.get('steps_taken', 0) + 1
        describe_current_room(game_state)
    else:
        print("Нельзя пойти в этом направлении.")


def take_item(game_state, item_name):
    current_room = game_state['current_room']
    if item_name in ROOMS[current_room['items']]:
        game_state['player_inventory'].append(
            ROOMS['current_room']['items'].pop()
            )
        print(f"Вы подняли: {game_state['player_inventory'][-1]}")
    else:
        print("Такого предмета здесь нет.")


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
