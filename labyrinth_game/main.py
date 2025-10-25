#!/usr/bin/env python3
# ruff: noqa: I001

import sys

from .constants import COMMANDS


from .player_actions import (
    attempt_open_treasure,
    get_input,
    move_player,
    show_inventory,
    take_item,
    use_item,
)
from .utils import describe_current_room, solve_puzzle


game_state = {
        'player_inventory': [],  # Инвентарь игрока
        'current_room': 'entrance',  # Текущая комната
        'game_over': False,  # Значения окончания игры
        'steps_taken': 0  # Количество шагов
}


def main():
    print('Добро пожаловать в Лабиринт сокровищ!')
    game_state.setdefault('game_over', False)
    describe_current_room(game_state)
    while not game_state.get('game_over', False):
        command = get_input(prompt="> ")
        process_command(game_state, command)


def process_command(game_state, command: str) -> None:
    # защита от None и пустых строк
    if command is None:
        return
    command = command.strip()
    if not command:
        return
    # игнорируем случайный введённый пользователем '>'
    if command.startswith('>'):
        command = command[1:].strip()
        directions = {'north', 'south', 'east', 'west'}
    low = command.lower()

    # поддержка однословных направлений без "go"
    directions = {'north', 'south', 'east', 'west'}
    if low in directions:
        move_player(game_state, low)
        return

    parts = command.split(maxsplit=1)
    action = parts[0].lower()
    arg = parts[1] if len(parts) > 1 else ""

    # диспетчер команд
    match action:
        case 'look':
            describe_current_room(game_state)
        case 'use':
            if not arg:
                print("Укажите предмет: use <item>")
            else:
                use_item(game_state, arg)
        case 'go':
            if not arg:
                print("Укажите направление: go <north|south|east|west>")
            else:
                move_player(game_state, arg)
        case 'take':
            if not arg:
                print("Укажите предмет: take <item>")
            else:
                take_item(game_state, arg)
        case 'inventory':
            show_inventory(game_state)
        case 'solve':
            if game_state.get('current_room') == 'treasure_room':
                attempt_open_treasure(game_state)
            else:
                solve_puzzle(game_state)
        case "help":
            show_help(COMMANDS)
        case 'quit':
            sys.exit('Спасибо за игру!')
        case _:
            print("Неизвестная команда. Введите 'help'.")


if __name__ == "__main__":
    main()


def show_help(commands: dict) -> None:
    """Печатает список доступных команд."""
    print("\nДоступные команды:")
    for cmd, desc in commands.items():
        print(f"  {cmd:<16} — {desc}")
