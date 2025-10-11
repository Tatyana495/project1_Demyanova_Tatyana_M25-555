def show_inventory(game_state):
    inventory = game_state['player_inventory']
    if inventory:
        print("Ваш инвентарь содержит:")
        for item in inventory:
            print("-", item)
    else:
        print("Инвентарь пуст.")
