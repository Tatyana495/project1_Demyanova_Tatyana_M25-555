# Функция отображения инвентаря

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
        ...
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"
