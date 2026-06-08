import json
import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ========== НАСТРОЙКИ ==========
API_TOKEN = '8035224372:AAHzoNW6OEvWa4uIbvLJMka1W3n7SlzdsKo'

ADMIN_ID = 5245567092
ADMIN_USERNAME = "Pah0mkaa"

# Файл для хранения прогресса
PROGRESS_FILE = 'user_progress.json'


# ========== РАБОТА С ФАЙЛАМИ ==========
def load_progress():
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_progress(progress):
    try:
        with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
            json.dump(progress, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False


# ========== ЛЕКЦИИ ПО РАЗДЕЛАМ ==========
sections = {
    'basics': {
        'name': '📘 Основы Python',
        'lessons': {
            'intro': {
                'name': 'Введение в Python',
                'theory': '💡 *Введение в Python*\n\nPython — это высокоуровневый язык программирования, который отличается простотой и читаемостью кода.\n\n✨ *Особенности Python:*\n• Простой и понятный синтаксис\n• Интерпретируемый язык\n• Динамическая типизация\n• Большое количество библиотек\n\n📌 *Первая программа:*\n```python\nprint("Привет, мир!")\n```'
            },
            'variables': {
                'name': 'Переменные и типы данных',
                'theory': '💡 *Переменные* — это контейнеры для хранения данных.\n\n📌 *Основные типы в Python:*\n• `int` — целые числа (10, -5, 100)\n• `float` — дробные числа (3.14, 2.5)\n• `str` — строки (\'Привет\', "Python")\n• `bool` — True/False\n• `list` — списки [1, 2, 3]\n• `dict` — словари {"key": "value"}\n\n✏️ *Пример:*\n```python\nage = 18          # int\nprice = 99.9      # float\nname = \'Анна\'     # str\nis_student = True # bool\nprint(age, name)\n```'
            },
            'strings': {
                'name': 'Работа со строками',
                'theory': '💡 *Строки* в Python — это последовательности символов.\n\n📌 *Основные операции со строками:*\n• Конкатенация: `"Hello" + " " + "World"`\n• Повторение: `"Hi" * 3`\n• Длина строки: `len("text")`\n• Доступ по индексу: `"Python"[0]`\n\n✏️ *Примеры:*\n```python\nname = "Alice"\ngreeting = f"Привет, {name}!"\nprint(greeting)\nprint(len(name))\nprint(name.upper())\n```'
            }
        }
    },
    'control': {
        'name': '🔀 Циклы и ветвления',
        'lessons': {
            'ifelse': {
                'name': 'Условный оператор if-else',
                'theory': '💡 *if-else* — ветвление программы.\n\n📌 *Синтаксис:*\n```python\nif условие:\n    # код если True\nelif другое_условие:\n    # код если другое условие True\nelse:\n    # код если все условия False\n```\n\n✏️ *Пример:*\n```python\nscore = 75\nif score >= 90:\n    print("Отлично!")\nelif score >= 60:\n    print("Хорошо")\nelse:\n    print("Нужно учиться")\n```'
            },
            'loops': {
                'name': 'Циклы for и while',
                'theory': '💡 *Циклы* — повторение действий.\n\n📌 *Цикл for:*\n```python\nfor i in range(5):\n    print(i)  # 0,1,2,3,4\n\nfor item in ["a", "b", "c"]:\n    print(item)\n```\n\n📌 *Цикл while:*\n```python\ncount = 0\nwhile count < 3:\n    print("Привет")\n    count += 1\n```'
            }
        }
    },
    'functions': {
        'name': '⚙️ Функции и модули',
        'lessons': {
            'functions_basic': {
                'name': 'Основы функций',
                'theory': '💡 *Функции* — переиспользуемые блоки кода.\n\n📌 *Синтаксис:*\n```python\ndef имя_функции(параметры):\n    # тело функции\n    return результат\n```\n\n✏️ *Пример:*\n```python\ndef greet(name):\n    return f"Привет, {name}!"\n\ndef sum_numbers(a, b):\n    return a + b\n\nprint(greet("Максим"))\nprint(sum_numbers(5, 3))\n```'
            },
            'modules': {
                'name': 'Импорт модулей',
                'theory': '💡 *Модули* — это файлы с кодом Python.\n\n📌 *Способы импорта:*\n```python\nimport math\nfrom random import randint\nimport datetime as dt\n```\n\n✏️ *Пример:*\n```python\nimport math\nimport random\n\nprint(math.sqrt(16))  # 4.0\nprint(random.randint(1, 10))\n```'
            }
        }
    },
    'collections': {
        'name': '📚 Коллекции данных',
        'lessons': {
            'lists': {
                'name': 'Списки (list)',
                'theory': '💡 *Списки* — изменяемые последовательности.\n\n📌 *Операции со списками:*\n```python\nnumbers = [1, 2, 3, 4, 5]\nnumbers.append(6)     # добавить элемент\nnumbers.remove(3)      # удалить элемент\nprint(numbers[0])       # доступ по индексу\nprint(len(numbers))     # длина списка\n```\n\n✏️ *Пример:*\n```python\nfruits = ["яблоко", "банан", "апельсин"]\nfor fruit in fruits:\n    print(fruit)\n```'
            },
            'dicts': {
                'name': 'Словари (dict)',
                'theory': '💡 *Словари* — хранят пары ключ-значение.\n\n📌 *Операции со словарями:*\n```python\nperson = {\n    "name": "Анна",\n    "age": 25,\n    "city": "Москва"\n}\nprint(person["name"])   # доступ по ключу\nperson["job"] = "teacher"  # добавление\n```'
            }
        }
    }
}

# ========== ЗАДАНИЯ ==========
tasks = {
    '1': {
        'title': 'Переменные и типы данных',
        'section': 'basics',
        'text': '📝 *Задание 1:*\nСоздайте переменную `age` с вашим возрастом и переменную `name` с вашим именем. Выведите их на экран с помощью `print()`.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'age' in ans and 'name' in ans and 'print' in ans,
        'hint': 'age = 20\nname = "Анна"\nprint(age, name)'
    },
    '2': {
        'title': 'Работа со строками',
        'section': 'basics',
        'text': '📝 *Задание 2:*\nСоздайте строку `text = "Python"` и выведите её длину, а также строку в верхнем регистре.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'len' in ans and 'upper' in ans and 'text' in ans,
        'hint': 'text = "Python"\nprint(len(text))\nprint(text.upper())'
    },
    '3': {
        'title': 'Условный оператор',
        'section': 'control',
        'text': '📝 *Задание 3:*\nНапишите программу, которая проверяет число `x`. Если x больше 0, вывести "Положительное", если меньше 0 - "Отрицательное", иначе "Ноль".',
        'check': lambda ans: 'if' in ans and 'elif' in ans and 'else' in ans,
        'hint': 'if x > 0:\n    print("Положительное")\nelif x < 0:\n    print("Отрицательное")\nelse:\n    print("Ноль")'
    },
    '4': {
        'title': 'Циклы for',
        'section': 'control',
        'text': '📝 *Задание 4:*\nС помощью цикла `for` и функции `range()` выведите числа от 1 до 10.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'for' in ans and 'range' in ans and 'print' in ans,
        'hint': 'for i in range(1, 11):\n    print(i)'
    },
    '5': {
        'title': 'Функции',
        'section': 'functions',
        'text': '📝 *Задание 5:*\nСоздайте функцию `multiply(a, b)`, которая принимает два числа и возвращает их произведение.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'def' in ans and 'multiply' in ans and 'return' in ans,
        'hint': 'def multiply(a, b):\n    return a * b'
    },
    '6': {
        'title': 'Импорт модулей',
        'section': 'functions',
        'text': '📝 *Задание 6:*\nИмпортируйте модуль `math` и выведите значение числа Пи (π) с помощью `math.pi`.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'import math' in ans and 'math.pi' in ans and 'print' in ans,
        'hint': 'import math\nprint(math.pi)'
    },
    '7': {
        'title': 'Работа со списками',
        'section': 'collections',
        'text': '📝 *Задание 7:*\nСоздайте список чисел от 1 до 5. Добавьте в него число 6 и выведите список.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: 'append' in ans and 'list' in ans or '[' in ans,
        'hint': 'numbers = [1, 2, 3, 4, 5]\nnumbers.append(6)\nprint(numbers)'
    },
    '8': {
        'title': 'Работа со словарями',
        'section': 'collections',
        'text': '📝 *Задание 8:*\nСоздайте словарь `person` с ключами "name" и "age". Заполните их своими данными и выведите словарь.\n\nНапишите код в ответном сообщении.',
        'check': lambda ans: '{' in ans and '}' in ans and 'name' in ans and 'age' in ans,
        'hint': 'person = {"name": "Анна", "age": 20}\nprint(person)'
    }
}

TOTAL_TASKS = len(tasks)

# ========== СОСТОЯНИЯ ПОЛЬЗОВАТЕЛЕЙ ==========
user_current_task = {}
user_progress = load_progress()


# ========== ФУНКЦИИ ПРОГРЕССА ==========
def get_user_progress(user_id):
    user_id = str(user_id)
    if user_id not in user_progress:
        user_progress[user_id] = {'completed_tasks': [], 'total_score': 0}
        save_progress(user_progress)
    return user_progress[user_id]


def update_progress(user_id, task_id):
    user_id = str(user_id)
    task_id = str(task_id)

    if user_id not in user_progress:
        user_progress[user_id] = {'completed_tasks': [], 'total_score': 0}

    if task_id not in user_progress[user_id]['completed_tasks']:
        user_progress[user_id]['completed_tasks'].append(task_id)
        user_progress[user_id]['total_score'] += 1
        save_progress(user_progress)
        return True
    return False


def create_progress_bar(completed, total, width=20):
    if total == 0:
        return "⬜" * width
    filled = int(round(width * completed / total))
    empty = width - filled
    bar = "🟩" * filled + "⬜" * empty
    percent = int(completed / total * 100)
    return f"{bar}\n📊 Прогресс: {completed}/{total} ({percent}%)"


def show_progress(message):
    user_id = message.chat.id
    progress = get_user_progress(user_id)
    completed_count = len(progress['completed_tasks'])

    text = f"🎯 *Ваш прогресс обучения:*\n\n"
    text += create_progress_bar(completed_count, TOTAL_TASKS)

    if completed_count > 0:
        text += f"\n\n✅ *Выполненные задания:*\n"
        for task_id in progress['completed_tasks']:
            if task_id in tasks:
                text += f"• Задание {task_id}: {tasks[task_id]['title']}\n"

    if completed_count < TOTAL_TASKS:
        remaining = TOTAL_TASKS - completed_count
        text += f"\n⏳ *Осталось выполнить:* {remaining} заданий"

    text += f"\n\n🏆 *Общий счёт:* {progress['total_score']} баллов"

    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('🔄 Обновить прогресс', callback_data='show_progress'))
    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))

    try:
        bot.edit_message_text(text, message.chat.id, message.message_id,
                              parse_mode='Markdown', reply_markup=markup)
    except:
        bot.send_message(message.chat.id, text, parse_mode='Markdown', reply_markup=markup)


# ========== КЛАВИАТУРЫ ==========
def main_menu():
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton('📚 Лекции', callback_data='sections_menu'),
        InlineKeyboardButton('📝 Задания', callback_data='tasks_sections_menu'),
        InlineKeyboardButton('📊 Мой прогресс', callback_data='show_progress'),
        InlineKeyboardButton('💬 Обратная связь', callback_data='feedback')
    )
    return markup


def sections_menu():
    markup = InlineKeyboardMarkup(row_width=1)
    for section_key, section in sections.items():
        markup.add(InlineKeyboardButton(section['name'], callback_data=f'section_{section_key}'))
    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))
    return markup


def lessons_menu(section_key):
    markup = InlineKeyboardMarkup(row_width=1)
    section = sections[section_key]
    for lesson_key, lesson in section['lessons'].items():
        markup.add(InlineKeyboardButton(lesson['name'], callback_data=f'lesson_{section_key}_{lesson_key}'))
    markup.add(InlineKeyboardButton('🔙 К разделам', callback_data='sections_menu'))
    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))
    return markup


def tasks_sections_menu():
    markup = InlineKeyboardMarkup(row_width=1)
    sections_with_tasks = {}
    for task_id, task in tasks.items():
        section = task.get('section', 'other')
        if section not in sections_with_tasks:
            sections_with_tasks[section] = []
        sections_with_tasks[section].append(task_id)

    for section_key, task_ids in sections_with_tasks.items():
        section_name = sections.get(section_key, {}).get('name', 'Задания')
        markup.add(InlineKeyboardButton(f'📚 {section_name} ({len(task_ids)})',
                                        callback_data=f'tasks_section_{section_key}'))

    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))
    return markup


def tasks_menu(section_key):
    markup = InlineKeyboardMarkup(row_width=1)
    for task_id, task in tasks.items():
        if task.get('section') == section_key:
            markup.add(InlineKeyboardButton(f'📝 Задание {task_id}: {task["title"]}',
                                            callback_data=f'task_{task_id}'))
    markup.add(InlineKeyboardButton('🔙 К разделам', callback_data='tasks_sections_menu'))
    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))
    return markup


def task_buttons(task_id):
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton('💡 Показать подсказку', callback_data=f'hint_{task_id}'),
        InlineKeyboardButton('✅ Проверить ответ', callback_data=f'check_{task_id}')
    )
    markup.add(
        InlineKeyboardButton('📊 Прогресс', callback_data='show_progress'),
        InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
    )
    return markup


# ========== ОБРАТНАЯ СВЯЗЬ ==========
def get_feedback_text():
    """Формирует сообщение с контактами администратора"""
    if ADMIN_USERNAME and ADMIN_USERNAME != "admin":
        contact_link = f"https://t.me/{ADMIN_USERNAME}"
        contact_text = f"@{ADMIN_USERNAME}"
    elif ADMIN_ID:
        contact_link = f"tg://user?id={ADMIN_ID}"
        contact_text = "администратора"
    else:
        contact_link = "#"
        contact_text = "администратора"

    text = (
        "💬 *Обратная связь*\n\n"
        "Мы ценим ваше мнение! Вы можете написать нам по следующим вопросам:\n\n"
        "• 💡 *Вопросы по курсу* — если что-то непонятно\n"
        "• 🐛 *Сообщения об ошибках* — если нашли баг\n"
        "• 💭 *Предложения по улучшению* — как сделать курс лучше\n"
        "• 📝 *Отзывы о боте* — поделитесь впечатлениями\n\n"
        f"📩 *Напишите нам:* {contact_text}\n\n"
        "✨ Мы обязательно ответим и учтём ваши пожелания!\n\n"
        "_Спасибо, что помогаете делать курс лучше!_"
    )

    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton('📩 Написать администратору', url=contact_link))
    markup.add(InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'))

    return text, markup


# ========== ОСНОВНЫЕ ОБРАБОТЧИКИ ==========
bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = str(message.chat.id)
    if user_id not in user_progress:
        user_progress[user_id] = {'completed_tasks': [], 'total_score': 0}
        save_progress(user_progress)

    text = ('🐍 *Добро пожаловать в бота по обучению Python!*\n\n'
            '🎯 Здесь вы сможете:\n'
            '• Изучать теорию Python по разделам\n'
            '• Выполнять практические задания\n'
            '• Отслеживать свой прогресс\n\n'
            '📚 Всего лекций: 9\n'
            '📝 Всего заданий: 8\n\n'
            'Выберите раздел:')

    bot.send_message(message.chat.id, text, parse_mode='Markdown', reply_markup=main_menu())


@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    # ===== ЛЕКЦИИ =====
    if call.data == 'sections_menu':
        text = '📚 *Выберите раздел лекций:*'
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=sections_menu())
        bot.answer_callback_query(call.id)

    elif call.data.startswith('section_'):
        section_key = call.data.split('_')[1]
        text = f'📚 *{sections[section_key]["name"]}*\n\nВыберите тему лекции:'
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=lessons_menu(section_key))
        bot.answer_callback_query(call.id)

    elif call.data.startswith('lesson_'):
        parts = call.data.split('_')
        section_key = parts[1]
        lesson_key = parts[2]
        lesson = sections[section_key]['lessons'][lesson_key]

        text = f'📖 *{lesson["name"]}*\n\n{lesson["theory"]}'
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('📚 К лекциям раздела', callback_data=f'section_{section_key}'),
            InlineKeyboardButton('🔙 К разделам', callback_data='sections_menu'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=markup)
        bot.answer_callback_query(call.id)

    # ===== ЗАДАНИЯ =====
    elif call.data == 'tasks_sections_menu':
        text = '📝 *Выберите раздел заданий:*'
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=tasks_sections_menu())
        bot.answer_callback_query(call.id)

    elif call.data.startswith('tasks_section_'):
        section_key = call.data.split('_')[2]
        section_name = sections.get(section_key, {}).get('name', 'Задания')
        text = f'📝 *{section_name}*\n\nВыберите задание:'
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=tasks_menu(section_key))
        bot.answer_callback_query(call.id)

    elif call.data.startswith('task_'):
        task_id = call.data.split('_')[1]
        task = tasks[task_id]
        user_current_task[call.message.chat.id] = task_id

        progress = get_user_progress(call.message.chat.id)

        if task_id in progress['completed_tasks']:
            text = f"✅ *Это задание уже выполнено!*\n\n{task['text']}"
        else:
            text = task['text']

        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=task_buttons(task_id))
        bot.answer_callback_query(call.id)

    elif call.data.startswith('hint_'):
        task_id = call.data.split('_')[1]
        task = tasks[task_id]

        text = f'💡 *Подсказка для задания {task_id}:*\n```python\n{task["hint"]}\n```'
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('🔙 К заданию', callback_data=f'task_{task_id}'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )

        bot.send_message(call.message.chat.id, text, parse_mode='Markdown', reply_markup=markup)
        bot.answer_callback_query(call.id)

    elif call.data.startswith('check_'):
        task_id = call.data.split('_')[1]
        text = '✏️ *Отправьте ваш код*\n\nНапишите решение задания в ответном сообщении:'
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('🔙 К заданию', callback_data=f'task_{task_id}'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )

        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=markup)
        bot.answer_callback_query(call.id)

    # ===== ПРОГРЕСС =====
    elif call.data == 'show_progress':
        show_progress(call.message)
        bot.answer_callback_query(call.id)

    # ===== ОБРАТНАЯ СВЯЗЬ =====
    elif call.data == 'feedback':
        text, markup = get_feedback_text()
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=markup, disable_web_page_preview=False)
        bot.answer_callback_query(call.id)

    # ===== ГЛАВНОЕ МЕНЮ =====
    elif call.data == 'main_menu':
        text = '🐍 *Главное меню:*\n\nВыберите раздел:'
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                              parse_mode='Markdown', reply_markup=main_menu())
        bot.answer_callback_query(call.id)

    bot.answer_callback_query(call.id)


# ===== ПРОВЕРКА ОТВЕТОВ НА ЗАДАНИЯ =====
@bot.message_handler(func=lambda message: True)
def check_answer(message):
    if message.text.startswith('/'):
        return

    user_id = message.chat.id

    if user_id not in user_current_task:
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu'),
            InlineKeyboardButton('📝 К заданиям', callback_data='tasks_sections_menu')
        )
        bot.reply_to(message, '❓ *Сначала выберите задание через меню "📝 Задания"*',
                     parse_mode='Markdown', reply_markup=markup)
        return

    task_id = user_current_task[user_id]
    task = tasks[task_id]

    progress = get_user_progress(user_id)
    if task_id in progress['completed_tasks']:
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('📝 К заданиям', callback_data='tasks_sections_menu'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )
        bot.reply_to(message, '✅ *Вы уже выполнили это задание!*\n\nПерейдите к следующему заданию.',
                     parse_mode='Markdown', reply_markup=markup)
        del user_current_task[user_id]
        return

    if task['check'](message.text.lower()):
        update_progress(user_id, task_id)
        completed_count = len(get_user_progress(user_id)['completed_tasks'])

        bot.reply_to(message,
                     f'✅ *Правильно! Отличная работа!*\n\n'
                     f'📊 Ваш прогресс: {completed_count}/{TOTAL_TASKS} заданий\n\n'
                     f'🎯 Так держать! Продолжайте изучение Python!',
                     parse_mode='Markdown')

        del user_current_task[user_id]

        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('📝 К списку заданий', callback_data='tasks_sections_menu'),
            InlineKeyboardButton('📊 Мой прогресс', callback_data='show_progress'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )
        bot.send_message(user_id, '🎉 *Что делаем дальше?*', reply_markup=markup)
    else:
        markup = InlineKeyboardMarkup()
        markup.add(
            InlineKeyboardButton('💡 Показать подсказку', callback_data=f'hint_{task_id}'),
            InlineKeyboardButton('🏠 В главное меню', callback_data='main_menu')
        )
        bot.reply_to(message, '❌ *Не совсем правильно.* Попробуйте ещё раз!\n\n'
                              f'💡 Если нужна помощь, нажмите кнопку "Подсказка"',
                     parse_mode='Markdown', reply_markup=markup)


# ========== ЗАПУСК БОТА ==========
if __name__ == '__main__':
    print('=' * 50)
    print('🤖 БОТ ПО ОБУЧЕНИЮ PYTHON ЗАПУЩЕН')
    print('=' * 50)

    total_lessons = sum(len(section['lessons']) for section in sections.values())
    print(f'📚 Всего разделов: {len(sections)}')
    print(f'📖 Всего лекций: {total_lessons}')
    print(f'📝 Всего заданий: {TOTAL_TASKS}')
    print(f'💾 Файл прогресса: {PROGRESS_FILE}')
    print('=' * 50)

    if API_TOKEN == 'YOUR_BOT_TOKEN':
        print('⚠️ ВНИМАНИЕ: Замените YOUR_BOT_TOKEN на реальный токен бота!')
        print('   Получить токен можно у @BotFather в Telegram')
    else:
        print('✅ Токен бота установлен')

    if ADMIN_USERNAME and ADMIN_USERNAME != "admin":
        print(f'✅ Обратная связь: @{ADMIN_USERNAME}')
    elif ADMIN_ID:
        print(f'✅ Обратная связь: ID {ADMIN_ID}')
    else:
        print('⚠️ Для обратной связи укажите ADMIN_USERNAME или ADMIN_ID')

    print('=' * 50)
    print('🎯 БОТ ГОТОВ К РАБОТЕ!')
    print('=' * 50)

    bot.infinity_polling()