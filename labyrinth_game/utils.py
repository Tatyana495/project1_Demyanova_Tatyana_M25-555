from .constants import ROOMS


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
