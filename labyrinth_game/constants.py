# labyrinth_game/constants.py
ROOMS = {
    'entrance': {
        'description': 'Вы в темном входе лабиринта...',
        'exits': {'north': 'hall', 'east': 'trap_room'},
        'items': ['torch'],
        'puzzle': None
    },
    'hall': {
        'description':
        'Большой зал с эхом.'
        'По центру стоит пьедестал с запечатанным сундуком.',
        'exits':
        {'south': 'entrance', 'west': 'library', 'north': 'treasure_room'},
        'items': [],
        'puzzle':
        ('На пьедестале надпись:"Назовите число, которое идет после девяти".'
         'Введите ответ цифрой или словом.', '10')
    },
    'trap_room': {
          'description':
          'Комната с хитрой плиточной поломкой. На стене видна надпись:'
          '"Осторожно — ловушка!"',
          'exits': {'west': 'entrance'},
          'items': ['rusty_key'],
          'puzzle':
          ('Система плит активна.'
           'Чтобы пройти, назовите слово "шаг" три раза подряд', 'шаг шаг шаг')
    },
    'library': {
          'description':
          'Пыльная библиотека. На полках старые свитки.'
          'Где-то здесь может быть ключ от сокровищницы.',
          'exits': {'east': 'hall', 'north': 'armory'},
          'items': ['ancient book'],
          'puzzle':
          ('В одном свитке загадка: "Что растет, когда его съедают?"',
           'резонанс')  # намеренно странная загадка
    },
    'armory': {
          'description':
          'Старая оружейная комната. На стене висит меч,'
          'рядом — небольшая бронзовая шкатулка.',
          'exits': {'south': 'library'},
          'items': ['sword', 'bronze box'],
          'puzzle': None
    },
    'treasure_room': {
          'description':
          'Комната, на столе большой сундук.'
          'Дверь заперта — нужен особый ключ',
          'exits': {'south': 'hall'},
          'items': ['treasure chest'],
          'puzzle':
          ('Дверь защищена кодом.'
           'Введите код (подсказка: это число пятикратного шага, 2*5= ? )',
           '10')
    },
    'garden': {
        'description': 'Небольшой внутренний сад: мох, '
        'крошечный фонтан и следы на земле.',
        'exits': {'north': 'entrance'},
        'items': ['map'],
        'puzzle': None
    },
    'observatory': {
        'description': 'Купольное помещение с прорезью в потолке. '
        'На столе лежит линза.',
        'exits': {'west': 'armory'},
        'items': ['lens'],
        'puzzle': 
        ('На стене формула: "3+3 = ?". Введите ответ цифрой.', '6')
    }
        }
