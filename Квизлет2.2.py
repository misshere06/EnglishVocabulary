import tkinter as tk
from tkinter import ttk, messagebox
import random
import re
import json
import os
import sys
from pathlib import Path

# --- КОНСТАНТЫ И ДАННЫЕ ---

def get_data_directory():
    """Возвращает путь к папке для хранения данных"""
    if getattr(sys, 'frozen', False):
        # Запущено как EXE - используем AppData
        app_data = os.getenv('APPDATA')
        app_dir = os.path.join(app_data, 'VocabularyMaster')
    else:
        # Запущено как скрипт - используем папку со скриптом
        app_dir = os.path.dirname(os.path.abspath(__file__))
    
    os.makedirs(app_dir, exist_ok=True)
    return app_dir

DATA_DIR = get_data_directory()
DEFAULT_FILE = os.path.join(DATA_DIR, "vocab_data.json")
PROGRESS_FILE = os.path.join(DATA_DIR, "vocab_progress.json")

# ... остальной код программы ...

# Цветовая палитра
COLORS = {
    'primary': '#2196F3',
    'primary_dark': '#1976D2',
    'primary_light': '#BBDEFB',
    'background': '#F5F7FA',
    'card_bg': '#FFFFFF',
    'text_primary': '#2C3E50',
    'text_secondary': '#7F8C8D',
    'success': '#27AE60',
    'error': '#E74C3C',
    'warning': '#F39C12',
    'border': '#E0E0E0',
}

# Шрифты
FONT_TITLE = ['Segoe UI', 18, 'bold']
FONT_HEADING = ['Segoe UI', 14, 'bold']
FONT_SUBHEADING = ['Segoe UI', 12, 'bold']
FONT_NORMAL = ['Segoe UI', 11]
FONT_LARGE = ['Segoe UI', 24, 'bold']
FONT_BUTTON = ['Segoe UI', 11, 'bold']

RAW_DATA = """
combine сочетать
trivial обыденный
foreigner иностранец
performance представление
stage сцена
summer house дача
mesmerising завораживающий
vivid memory яркое воспоминание
appreciation признательность
blend сочетание
intimate indoor setting закрытая обстановка
unique уникальный
vibrant atmosphere живая атмосфера
deepend углублять
accidentally случайно
hit ударить
to be scared быть напуганным
intensely fulfilling чрезвычальное насыщение
remarkably удивительно
reconnected восстановить связь
memorable памятный
deep sense глубокое чувство
unlike в отличие
lead an army возглавлять армию
force сила
violence насилие
impose навязывать
rather than больше чем
to be qualified получать диплом
prejudice предубеждение
injustice несправедливость
beliefs убеждения
resist сопротивляться
nationalist movement националистическое движение
regard считать
aim цель
civil disobedience гражданское неповиновение
assassin убийца
numerous множество
expand расширять

spirital духовный
inner внутренний
link ссылка
tremendous огромный
narrow узкий
wireless network беспроводная связь
connection подключение
to browse просматривать
search engine поисковая система
navigating искать что-то в интернете
aimlessly бесцельно
frequently asked questions часто задаваемые вопросы
bookmark закладка
hit website взаимодействие на странице
log on регистрироваться
log in войти
log out выйти
store data on хранить данные на
attachment вложение
enable позволять
to locate определить
rewarding вознаграждение, стоящее
embark приступать
prevention предотвращение 
assume предполагать 
offensive наступление, оскорбительный
aback ошеломленный
defensive оборонительный
jet lag смена часовых поясов 
overwhelmed узнурен, без энергии
trickier обманщик
reference ссылка
doubt сомнение
clarify уточнить
midst посреди
newbie новичок
acceptable приемлемый
attentiveness внимательность
counterpart коллега
rely   полагаться 
conglomerate совокупность 
observational skills навыки наблюдения
accumulation накопление
remedy средство
genuinely seeking искренне ищущий
honour честь
accomplished выполненный 
frame рамка
id est то есть
ounce капелька
prevention профилактика
pound of cure фунт лечения
intention намерения
take aback озадачить
keep private обеспечить конфиденциальность
privacy settings настройки конфиденциальности
timeline лента, галерея
tag отметка
tagged быть отмеченным
direct messages   личные сообщения
footprint цифровой след
coexist сосуществовать
confession признание
labor роды
implementation внедрение
entrepreneurs предприниматели
impregnable неуязвимый 
caregiver  сиделка
blueprint план, чертеж
serendipity счастливая случайность
robust technologies надежные технологии
gross domestic product валовый внутренний продукт
leveraging воздействие
irreplaceable незаменимый
 to make a confession сделать признание
to admit признаться
to spare smb from doing smth избавить от необходимости делать что-то
to take precedence over smth быть важнее чего-то
to pour your soul into smth вкладывать душу
implementation реализация 
a paradigm shift смена парадигмы
rocket fuel ракетное топливо
dramatic changes значительные перемены 
a malignant tumour злокачественная опухоль
labor of love труд любви
powerful force мощная сила
to leverage smth использовать с максимальной отдачей
anxiously тревожно
to be about to в преддверии событий
get fired быть уволенным
sellary зарплата
self development саморазвитие
crucial ключевой
excel превосходить
to make a confession сделать признание
explore исследовать
celebrate праздновать
exchange currency обменивать валюту
joyful радостный 
relatives родственники
nevertheless тем не менее
spin вращаться
throughout везде, всюду
receive получать
snowmobile снегоход
immerse погружаться
up to date обновлять
ice rink каток
eventful насыщенный
adventure приключение
report отчет
claim заявлять
suffer from страдать от
shift worker сменный рабочий
significantly значительно
examine обследовать
compare сравнить
staff персонал
announce объявлять
redundancies сокращения 
to be likely to вероятно 
spokesman представитель
to explain объяснять
disappointing разочаровывающий 
to blame for обвинять
decision решение
work out тренироваться
admit признавать
overweight лишний вес
previously ранее 
sloth лентяй 
abuse/misuse злоупотреблять
introduce представить
overuse чрезмерное использование
proposale предложение
regulation поправка
law закон
prevent предотвратить
defend защищаться
recent недавний
the poorest самый бедный
to own владеть
to earn заработать
in advance заранее
a loan ссуда, кредит
afford позволить
fix/repair чинить
to last длиться 
to pass/failed the exam сдать/ провалить экзамен
to agree to/with согласиться с 
to agree on/upon согласиться на/по поводу
to arrive at an agreement достичь соглашения
to arrive at an compromise достичь компромисса
to arrive at an conclusion перейти к выводу 
to arrive at an decision  принять решение
to call for/on призвать на, обратиться
to deal with иметь дело
to count on рассчитывать
hear of услышать
insist on/upon настаивать на 
interfere with вмешиваться в 
laugh at смеяться над
put up with терпеть
refer to ссылаться
rely on/upon полагаться
send for приглашать
find fault with находить недостатки
make fun of высмеивать
pay attention to обращать внимание на
account for отчитываться
operate on  осуществить операцию 
provide for обеспечивать
lose sight of терять из виду
make use of использовать
to put an end to положить конец
to take (no) notice to (не) обращать внимания на 
essential/required  необходимый 
risky thing  опасные трюки 
to lend одолжить кому то
borrow  занять у кого-то 
obstinate упрямый
tiny lambs маленькие ягнята
a bunch свод
obvious очевидный
survey опрос
online privacy онлайн конфиденциальность
usable security используемая защита 
phishing фишинг
keeping us safe обеспечивать безопасность
figure out   обозначить, разобраться
common mistakes частные ошибки
secure sites  защищенные сайты
compromise security  поставить безопасность под угрозу
password policy политика использования паролей 
reuse многократное использование
exclamation mark восклицательный знак 
to be forced вынужден
area of research актуальная область
average среднее
to vary отличаться
overall в общем
related to связанный 
tempting заманчивый
crash взломать
sequence комбинация
improve улучшать
avoid избегать
dictionary passwords словарь паролей 
decipher расшифровывать 
to be frustrated разочаровываться
password entropy хаос паролей
rule of thumb эмпирическое правило
reluctant неохотно
scrambled form  искаженная форма 
a bunch of набор 
requirement требования
approximate calculation  приблизительный расчет
a number or amount of число или количество
measure of strength of password мера надежности пароля
as an obligation как обязательство
unwilling нежелание 
to be annoyed when you can't doing smth раздражаться когда не можешь добиться чего-то
encoded form закодированная форма
devastate повреждать,опустошать
engaging увлекательный
decimate разрушать
visceral сильно эмоциональный 
fabricate/ produce изготавливать
scalable масштабируемый 
brute-force грубая сила
articulate выражать
intuitive интуитивный 
going forward  забегая наперед
stagnant неподвижный
utopian невозможный
decouple разделять
panacea панацея
imminent  неизбежный
adaptable адаптируемый
accelerating ускорение
incremental  постепенный
exponential стремительный 
permutation перестановка
rationalise рационализировать
capability возможность
perceive воспринимать
low wage низкая зарплата
blue collar job рабочая профессия
relatively относительно 
impact влияние
significant unemployment значительная безработица
declining снижение
soaring взлетающий
inequality неравенство
vibrant яркий
distribution распределение
straightforward прямолинейный 
guaranteed  гарантировано
"""

class DataManager:
    def __init__(self):
        self.vocab = {}
        self.progress = {}
        self.load_data()
        self.load_progress()

    def parse_raw_data(self, text):
        vocab = {}
        for line in text.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
            match = re.search(r'\s{2,}|\s+(?=[\u0400-\u04FF])', line)
            if match:
                idx = match.start()
                eng = line[:idx].strip()
                rus = line[idx:].strip()
                if eng and rus:
                    vocab[eng] = rus
        return vocab

    def load_data(self):
        if os.path.exists(DEFAULT_FILE):
            try:
                with open(DEFAULT_FILE, 'r', encoding='utf-8') as f:
                    self.vocab = json.load(f)
            except:
                self.vocab = self.parse_raw_data(RAW_DATA)
                self.save_data()
        else:
            self.vocab = self.parse_raw_data(RAW_DATA)
            self.save_data()

    def save_data(self):
        with open(DEFAULT_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.vocab, f, ensure_ascii=False, indent=2)

    def load_progress(self):
        if os.path.exists(PROGRESS_FILE):
            try:
                with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
                    self.progress = json.load(f)
            except:
                self.progress = {}
        else:
            self.progress = {}

    def save_progress(self):
        with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, ensure_ascii=False, indent=2)

    def update_progress(self, word, is_correct):
        if word not in self.progress:
            self.progress[word] = {'correct': 0, 'wrong': 0, 'learned': False}
        
        if is_correct:
            self.progress[word]['correct'] += 1
            if self.progress[word]['correct'] >= 3:
                self.progress[word]['learned'] = True
        else:
            self.progress[word]['wrong'] += 1
            self.progress[word]['learned'] = False
        
        self.save_progress()

    def get_learned_count(self):
        return sum(1 for w in self.progress.values() if w.get('learned', False))

    def get_total_count(self):
        return len(self.vocab)

    def add_word(self, eng, rus):
        eng = eng.strip()
        rus = rus.strip()
        if not eng or not rus:
            return False, "Оба поля должны быть заполнены"
        if eng in self.vocab:
            return False, "Такое английское слово уже есть"
        self.vocab[eng] = rus
        self.save_data()
        return True, "Добавлено"

    def delete_word(self, eng):
        if eng in self.vocab:
            del self.vocab[eng]
            self.save_data()
        if eng in self.progress:
            del self.progress[eng]
            self.save_progress()
        return True

    def get_list(self):
        return list(self.vocab.items())

    def get_random_pair(self, exclude_learned=False):
        if not self.vocab:
            return None, None
        
        items = list(self.vocab.items())
        
        if exclude_learned:
            items = [(k, v) for k, v in items if not self.progress.get(k, {}).get('learned', False)]
        
        if not items:
            return None, None
            
        return random.choice(items)


class LearningFrame(tk.Frame):
    def __init__(self, parent, data_manager, on_action_callback, on_next_callback):
        super().__init__(parent)
        self.configure(bg=COLORS['background'])
        
        self.dm = data_manager
        self.mode_var = tk.StringVar(value="flashcard_en_ru")
        self.current_pair = (None, None)
        self.score = 0
        self.total = 0
        self.quiz_buttons = []
        self.answer_shown = False
        
        # Callbacks для клавиш
        self.on_action_callback = on_action_callback
        self.on_next_callback = on_next_callback

        self.create_widgets()
        self.load_new_word()

    def create_widgets(self):
        self.stats_frame = tk.Frame(self, bg=COLORS['primary'], height=60)
        self.stats_frame.pack(fill=tk.X, side=tk.TOP)
        self.stats_frame.pack_propagate(False)
        
        self.score_frame = tk.Frame(self.stats_frame, bg=COLORS['primary'])
        self.score_frame.pack(side=tk.LEFT, padx=20, pady=10)
        
        self.score_label = tk.Label(self.score_frame, text="Счет: 0", 
                                     font=FONT_HEADING, 
                                     fg='white', bg=COLORS['primary'])
        self.score_label.pack(side=tk.LEFT)
        
        self.total_label = tk.Label(self.score_frame, text=" | Всего: 0", 
                                     font=FONT_NORMAL, 
                                     fg=COLORS['primary_light'], bg=COLORS['primary'])
        self.total_label.pack(side=tk.LEFT)
        
        self.learned_frame = tk.Frame(self.stats_frame, bg=COLORS['primary'])
        self.learned_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        self.learned_label = tk.Label(self.learned_frame, text="Изучено: 0 / 0", 
                                       font=FONT_SUBHEADING, 
                                       fg='white', bg=COLORS['primary'])
        self.learned_label.pack()
        
        self.main_container = tk.Frame(self, bg=COLORS['background'])
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        mode_frame = tk.LabelFrame(self.main_container, text="Режим обучения", 
                                    font=FONT_SUBHEADING,
                                    fg=COLORS['text_primary'], bg=COLORS['card_bg'],
                                    padx=15, pady=15)
        mode_frame.pack(fill=tk.X, pady=(0, 15))
        
        modes = [
            ("📇 Карточки EN→RU", "flashcard_en_ru"),
            ("📇 Карточки RU→EN", "flashcard_ru_en"),
            ("⌨️ Набор текста", "typing"),
            ("✅ Тест EN→RU", "quiz_en_ru"),
            ("✅ Тест RU→EN", "quiz_ru_en"),
        ]
        for text, val in modes:
            rb = tk.Radiobutton(mode_frame, text=text, variable=self.mode_var, 
                               value=val, command=self.reset_game,
                               font=FONT_NORMAL, bg=COLORS['card_bg'],
                               fg=COLORS['text_primary'], selectcolor=COLORS['primary_light'],
                               activebackground=COLORS['card_bg'], activeforeground=COLORS['primary'])
            rb.pack(side=tk.LEFT, padx=10)
        
        self.card_frame = tk.Frame(self.main_container, bg=COLORS['card_bg'], 
                                    relief=tk.FLAT, bd=0)
        self.card_frame.pack(fill=tk.BOTH, expand=True)
        
        self.card_shadow = tk.Frame(self.main_container, bg='#E0E0E0', height=2)
        self.card_shadow.pack(fill=tk.X, before=self.card_frame)

        self.question_label = tk.Label(self.card_frame, text="", 
                                        font=FONT_LARGE, 
                                        bg=COLORS['card_bg'], 
                                        fg=COLORS['text_primary'],
                                        wraplength=600, justify="center")
        self.question_label.pack(pady=30)

        self.feedback_label = tk.Label(self.card_frame, text="", 
                                        font=FONT_NORMAL, 
                                        bg=COLORS['card_bg'], 
                                        fg=COLORS['text_secondary'])
        self.feedback_label.pack(pady=15)

        self.answer_container = tk.Frame(self.card_frame, bg=COLORS['card_bg'])
        self.answer_container.pack(fill=tk.BOTH, expand=True, pady=10)

        self.ctrl_frame = tk.Frame(self.main_container, bg=COLORS['background'])
        self.ctrl_frame.pack(fill=tk.X, pady=(15, 0))

        self.action_btn = tk.Button(self.ctrl_frame, text="Показать ответ (Enter)", 
                                     font=FONT_BUTTON,
                                     bg=COLORS['primary'], fg='white',
                                     activebackground=COLORS['primary_dark'],
                                     activeforeground='white',
                                     relief=tk.FLAT, bd=0, padx=20, pady=12,
                                     cursor='hand2', command=self.on_action)
        self.action_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.action_btn.bind("<Enter>", lambda e: self.action_btn.config(bg=COLORS['primary_dark']))
        self.action_btn.bind("<Leave>", lambda e: self.action_btn.config(bg=COLORS['primary']))

        self.next_btn = tk.Button(self.ctrl_frame, text="Следующее слово (→)", 
                                   font=FONT_BUTTON,
                                   bg=COLORS['success'], fg='white',
                                   activebackground='#1E8449',
                                   activeforeground='white',
                                   relief=tk.FLAT, bd=0, padx=20, pady=12,
                                   cursor='hand2', command=self.load_new_word, state=tk.DISABLED)
        self.next_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        self.next_btn.bind("<Enter>", lambda e: self.next_btn.config(bg='#1E8449') if self.next_btn.cget('state') == 'normal' else None)
        self.next_btn.bind("<Leave>", lambda e: self.next_btn.config(bg=COLORS['success']) if self.next_btn.cget('state') == 'normal' else None)
        
        self.hint_label = tk.Label(self.main_container, 
                                    text="💡 Enter — показать/проверить  |  → — следующее слово", 
                                    font=FONT_NORMAL, 
                                    bg=COLORS['background'], 
                                    fg=COLORS['text_secondary'])
        self.hint_label.pack(pady=10)

    def reset_game(self):
        self.score = 0
        self.total = 0
        self.score_label.config(text="Счет: 0")
        self.total_label.config(text=" | Всего: 0")
        self.update_learned_label()
        self.load_new_word()

    def update_learned_label(self):
        learned = self.dm.get_learned_count()
        total = self.dm.get_total_count()
        self.learned_label.config(text=f"Изучено: {learned} / {total}")

    def load_new_word(self):
        for btn in self.quiz_buttons:
            btn.destroy()
        self.quiz_buttons = []
        for widget in self.answer_container.winfo_children():
            widget.destroy()
        
        self.feedback_label.config(text="", fg=COLORS['text_secondary'])
        self.next_btn.config(state=tk.DISABLED)
        self.action_btn.config(state=tk.NORMAL)
        self.answer_shown = False
        
        mode = self.mode_var.get()
        self.action_btn.config(text="Показать ответ (Enter)" if "flashcard" in mode else "Проверить (Enter)")

        eng, rus = self.dm.get_random_pair()
        if eng is None:
            self.question_label.config(text="🎉 Все слова изучены!")
            self.feedback_label.config(text="Поздравляем! Вы выучили все слова.", fg=COLORS['success'])
            self.action_btn.config(state=tk.DISABLED)
            return
            
        self.current_pair = (eng, rus)

        if mode == "flashcard_en_ru":
            self.question_label.config(text=eng)
            self.feedback_label.config(text="?")
        elif mode == "flashcard_ru_en":
            self.question_label.config(text=rus)
            self.feedback_label.config(text="?")
        elif mode == "typing":
            self.question_label.config(text=rus)
            self.feedback_label.config(text="Введите перевод на английском:", fg=COLORS['text_secondary'])
            self.entry = tk.Entry(self.answer_container, font=FONT_NORMAL,
                                  bg=COLORS['background'], fg=COLORS['text_primary'],
                                  relief=tk.FLAT, bd=2, highlightthickness=2,
                                  highlightbackground=COLORS['border'],
                                  highlightcolor=COLORS['primary'])
            self.entry.pack(fill=tk.X, padx=50, pady=10)
            self.entry.focus()
            self.action_btn.config(text="Проверить (Enter)")
        elif mode.startswith("quiz"):
            self.setup_quiz(mode, eng, rus)
        
        self.update_learned_label()

    def setup_quiz(self, mode, correct_eng, correct_rus):
        is_reverse = "ru_en" in mode
        question = correct_rus if is_reverse else correct_eng
        correct_answer = correct_eng if is_reverse else correct_rus
        
        self.question_label.config(text=question)
        self.feedback_label.config(text="Выберите правильный вариант:", fg=COLORS['text_secondary'])

        all_vals = list(self.dm.vocab.values()) if not is_reverse else list(self.dm.vocab.keys())
        
        distractors = [x for x in all_vals if x != correct_answer]
        if len(distractors) < 3:
            distractors = distractors + ["dummy"] * (3 - len(distractors))
            
        options = random.sample(distractors, 3) + [correct_answer]
        random.shuffle(options)

        for opt in options:
            btn = tk.Button(self.answer_container, text=opt, 
                           font=FONT_NORMAL,
                           bg=COLORS['card_bg'], fg=COLORS['text_primary'],
                           activebackground=COLORS['primary_light'],
                           activeforeground=COLORS['primary_dark'],
                           relief=tk.FLAT, bd=1, padx=15, pady=10,
                           cursor='hand2',
                           command=lambda o=opt: self.check_quiz(o, correct_answer))
            btn.pack(fill=tk.X, pady=5, padx=50)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=COLORS['primary_light']))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=COLORS['card_bg']))
            self.quiz_buttons.append(btn)

    def on_action(self):
        if self.answer_shown:
            return
            
        mode = self.mode_var.get()
        eng, rus = self.current_pair

        if eng is None:
            return

        if "flashcard" in mode:
            answer = rus if "en_ru" in mode else eng
            self.feedback_label.config(text=answer, fg=COLORS['primary'])
            self.next_btn.config(state=tk.NORMAL)
            self.action_btn.config(state=tk.DISABLED)
            self.answer_shown = True
            self.dm.update_progress(eng, True)
            self.update_learned_label()
        
        elif mode == "typing":
            user_input = self.entry.get().strip().lower()
            correct = eng.strip().lower()
            self.check_typing(user_input, correct)

    def check_typing(self, user, correct):
        if self.answer_shown:
            return
            
        self.total += 1
        eng_display = self.current_pair[0]
        
        is_correct = (user == correct)
        self.dm.update_progress(eng_display, is_correct)
        
        if is_correct:
            self.score += 1
            self.feedback_label.config(text="✓ Верно!", fg=COLORS['success'])
            self.score_label.config(text=f"Счет: {self.score}")
            self.entry.config(state=tk.DISABLED, disabledbackground=COLORS['success'],
                             disabledforeground='white')
        else:
            self.feedback_label.config(text=f"✗ Ошибка. Правильно: {eng_display}", fg=COLORS['error'])
            self.entry.config(state=tk.DISABLED, disabledbackground=COLORS['error'],
                             disabledforeground='white')
        
        self.total_label.config(text=f" | Всего: {self.total}")
        self.next_btn.config(state=tk.NORMAL)
        self.action_btn.config(state=tk.DISABLED)
        self.answer_shown = True
        self.update_learned_label()

    def check_quiz(self, selected, correct):
        if self.answer_shown:
            return
            
        for btn in self.quiz_buttons:
            btn.config(state=tk.DISABLED)
            if btn.cget("text") == correct:
                btn.config(bg=COLORS['success'], fg='white')
            elif btn.cget("text") == selected:
                btn.config(bg=COLORS['error'], fg='white')
        
        self.total += 1
        eng_display = self.current_pair[0]
        is_correct = (selected == correct)
        self.dm.update_progress(eng_display, is_correct)
        
        if is_correct:
            self.score += 1
            self.feedback_label.config(text="✓ Верно!", fg=COLORS['success'])
            self.score_label.config(text=f"Счет: {self.score}")
        else:
            self.feedback_label.config(text=f"✗ Ошибка. Правильно: {correct}", fg=COLORS['error'])
            
        self.total_label.config(text=f" | Всего: {self.total}")
        self.next_btn.config(state=tk.NORMAL)
        self.action_btn.config(state=tk.DISABLED)
        self.answer_shown = True
        self.update_learned_label()


class ManagerFrame(tk.Frame):
    def __init__(self, parent, data_manager, switch_callback):
        super().__init__(parent)
        self.configure(bg=COLORS['background'])
        
        self.dm = data_manager
        self.switch_callback = switch_callback
        self.create_widgets()
        self.refresh_list()

    def create_widgets(self):
        self.header_frame = tk.Frame(self, bg=COLORS['primary'], height=60)
        self.header_frame.pack(fill=tk.X, side=tk.TOP)
        self.header_frame.pack_propagate(False)
        
        self.title_label = tk.Label(self.header_frame, text="📖 Управление словарем",
                                     font=FONT_TITLE,
                                     fg='white', bg=COLORS['primary'])
        self.title_label.pack(pady=15)

        stats_frame = tk.Frame(self, bg=COLORS['background'])
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.total_label = tk.Label(stats_frame, text="Всего слов: 0", 
                                     font=FONT_SUBHEADING,
                                     bg=COLORS['background'], fg=COLORS['text_primary'])
        self.total_label.pack(side=tk.LEFT, padx=10)
        
        self.learned_label = tk.Label(stats_frame, text="Изучено: 0", 
                                       font=FONT_SUBHEADING,
                                       bg=COLORS['background'], fg=COLORS['success'])
        self.learned_label.pack(side=tk.LEFT, padx=10)
        
        self.refresh_stats()

        add_frame = tk.LabelFrame(self, text="Добавить новое слово",
                                   font=FONT_SUBHEADING,
                                   fg=COLORS['text_primary'], bg=COLORS['card_bg'],
                                   padx=15, pady=15)
        add_frame.pack(fill=tk.X, padx=20, pady=10)

        tk.Label(add_frame, text="EN:", font=FONT_NORMAL,
                 bg=COLORS['card_bg'], fg=COLORS['text_primary']).grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.entry_en = tk.Entry(add_frame, font=FONT_NORMAL, width=30,
                                  bg=COLORS['background'], fg=COLORS['text_primary'],
                                  relief=tk.FLAT, bd=2, highlightthickness=2,
                                  highlightbackground=COLORS['border'],
                                  highlightcolor=COLORS['primary'])
        self.entry_en.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(add_frame, text="RU:", font=FONT_NORMAL,
                 bg=COLORS['card_bg'], fg=COLORS['text_primary']).grid(row=0, column=2, padx=5, pady=5, sticky=tk.E)
        self.entry_ru = tk.Entry(add_frame, font=FONT_NORMAL, width=30,
                                  bg=COLORS['background'], fg=COLORS['text_primary'],
                                  relief=tk.FLAT, bd=2, highlightthickness=2,
                                  highlightbackground=COLORS['border'],
                                  highlightcolor=COLORS['primary'])
        self.entry_ru.grid(row=0, column=3, padx=5, pady=5)

        self.add_btn = tk.Button(add_frame, text="➕ Добавить",
                                  font=FONT_BUTTON,
                                  bg=COLORS['primary'], fg='white',
                                  activebackground=COLORS['primary_dark'],
                                  activeforeground='white',
                                  relief=tk.FLAT, bd=0, padx=15, pady=8,
                                  cursor='hand2', command=self.add_word)
        self.add_btn.grid(row=0, column=4, padx=15, pady=5)
        self.add_btn.bind("<Enter>", lambda e: self.add_btn.config(bg=COLORS['primary_dark']))
        self.add_btn.bind("<Leave>", lambda e: self.add_btn.config(bg=COLORS['primary']))

        list_frame = tk.LabelFrame(self, text="Словарь",
                                    font=FONT_SUBHEADING,
                                    fg=COLORS['text_primary'], bg=COLORS['card_bg'],
                                    padx=10, pady=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        style = ttk.Style()
        style.configure("Modern.Treeview",
                       background=COLORS['card_bg'],
                       foreground=COLORS['text_primary'],
                       fieldbackground=COLORS['card_bg'],
                       rowheight=30,
                       font=FONT_NORMAL)
        style.configure("Modern.Treeview.Heading",
                       background=COLORS['primary'],
                       foreground='white',
                       font=FONT_SUBHEADING)
        style.map("Modern.Treeview",
                 background=[('selected', COLORS['primary_light'])],
                 foreground=[('selected', COLORS['primary_dark'])])

        columns = ("num", "en", "ru", "status")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15,
                                  style="Modern.Treeview")
        self.tree.heading("num", text="№")
        self.tree.heading("en", text="Английский")
        self.tree.heading("ru", text="Русский")
        self.tree.heading("status", text="Статус")
        
        self.tree.column("num", width=50, anchor=tk.CENTER)
        self.tree.column("en", width=220)
        self.tree.column("ru", width=350)
        self.tree.column("status", width=80, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tree.bind("<Double-1>", self.toggle_learned)

        btn_frame = tk.Frame(self, bg=COLORS['background'])
        btn_frame.pack(fill=tk.X, padx=20, pady=10)

        ttk.Button(btn_frame, text="🗑️ Удалить", style="Modern.TButton",
                   command=self.delete_word).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 Обновить", style="Modern.TButton",
                   command=self.refresh_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔁 Сбросить прогресс", style="Modern.TButton",
                   command=self.reset_progress).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="← Назад к обучению", style="Modern.TButton",
                   command=lambda: self.switch_callback("learn")).pack(side=tk.RIGHT, padx=5)

    def refresh_stats(self):
        total = self.dm.get_total_count()
        learned = self.dm.get_learned_count()
        self.total_label.config(text=f"Всего слов: {total}")
        self.learned_label.config(text=f"Изучено: {learned}")

    def refresh_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        vocab_list = self.dm.get_list()
        for idx, (eng, rus) in enumerate(vocab_list, 1):
            status = "✓" if self.dm.progress.get(eng, {}).get('learned', False) else "○"
            status_color = COLORS['success'] if status == "✓" else COLORS['text_secondary']
            self.tree.insert("", tk.END, values=(idx, eng, rus, status), tags=(status,))
            self.tree.tag_configure(status, foreground=status_color)
        
        self.refresh_stats()

    def toggle_learned(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        
        item = self.tree.item(selected[0])
        eng = item["values"][1]
        
        if eng not in self.dm.progress:
            self.dm.progress[eng] = {'correct': 0, 'wrong': 0, 'learned': False}
        
        self.dm.progress[eng]['learned'] = not self.dm.progress[eng]['learned']
        self.dm.save_progress()
        self.refresh_list()

    def add_word(self):
        eng = self.entry_en.get()
        rus = self.entry_ru.get()
        success, msg = self.dm.add_word(eng, rus)
        if success:
            messagebox.showinfo("✓ Успех", msg)
            self.entry_en.delete(0, tk.END)
            self.entry_ru.delete(0, tk.END)
            self.refresh_list()
        else:
            messagebox.showerror("✗ Ошибка", msg)

    def delete_word(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("⚠ Внимание", "Выберите слово для удаления")
            return
        
        item = self.tree.item(selected[0])
        eng = item["values"][1]
        
        if messagebox.askyesno("⚠ Подтверждение", f"Удалить слово '{eng}'?"):
            self.dm.delete_word(eng)
            self.refresh_list()

    def reset_progress(self):
        if messagebox.askyesno("⚠ Подтверждение", "Сбросить весь прогресс изучения?"):
            self.dm.progress = {}
            self.dm.save_progress()
            self.refresh_list()


class VocabularyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("English Vocabulary Master")
        self.root.geometry("1000x800")
        self.root.configure(bg=COLORS['background'])
        
        self.dm = DataManager()
        
        # Привязка клавиш к главному окну - ИСПРАВЛЕНО
        self.root.bind("<Return>", self.on_global_enter)
        self.root.bind("<KP_Enter>", self.on_global_enter)
        self.root.bind("<Right>", self.on_global_right)
        self.root.bind("<KP_Right>", self.on_global_right)
        
        self.nav_frame = tk.Frame(root, bg=COLORS['primary_dark'], height=70)
        self.nav_frame.pack(fill=tk.X, side=tk.TOP)
        self.nav_frame.pack_propagate(False)
        
        self.app_title = tk.Label(self.nav_frame, text="🎓 English Vocabulary Master",
                                   font=FONT_TITLE,
                                   fg='white', bg=COLORS['primary_dark'])
        self.app_title.pack(side=tk.LEFT, padx=20, pady=15)
        
        self.btn_learn = tk.Button(self.nav_frame, text="📚 Обучение",
                                    font=FONT_BUTTON,
                                    bg=COLORS['primary'], fg='white',
                                    activebackground=COLORS['primary_light'],
                                    activeforeground=COLORS['primary_dark'],
                                    relief=tk.FLAT, bd=0, padx=20, pady=10,
                                    cursor='hand2', command=lambda: self.show_frame("learn"))
        self.btn_learn.pack(side=tk.LEFT, padx=10, pady=15)
        self.btn_learn.bind("<Enter>", lambda e: self.btn_learn.config(bg=COLORS['primary_light'], fg=COLORS['primary_dark']))
        self.btn_learn.bind("<Leave>", lambda e: self.btn_learn.config(bg=COLORS['primary'], fg='white'))
        
        self.btn_manage = tk.Button(self.nav_frame, text="📖 Словарь",
                                     font=FONT_BUTTON,
                                     bg=COLORS['primary'], fg='white',
                                     activebackground=COLORS['primary_light'],
                                     activeforeground=COLORS['primary_dark'],
                                     relief=tk.FLAT, bd=0, padx=20, pady=10,
                                     cursor='hand2', command=lambda: self.show_frame("manage"))
        self.btn_manage.pack(side=tk.LEFT, padx=10, pady=15)
        self.btn_manage.bind("<Enter>", lambda e: self.btn_manage.config(bg=COLORS['primary_light'], fg=COLORS['primary_dark']))
        self.btn_manage.bind("<Leave>", lambda e: self.btn_manage.config(bg=COLORS['primary'], fg='white'))
        
        self.nav_stats = tk.Label(self.nav_frame, text="",
                                   font=FONT_NORMAL,
                                   fg='white', bg=COLORS['primary_dark'])
        self.nav_stats.pack(side=tk.RIGHT, padx=20, pady=20)
        self.update_nav_stats()

        self.container = tk.Frame(root, bg=COLORS['background'])
        self.container.pack(fill=tk.BOTH, expand=True)

        self.frames = {}
        # Передаем callback функции для обработки клавиш
        self.frames["learn"] = LearningFrame(self.container, self.dm, 
                                              self.on_action, self.on_next)
        self.frames["manage"] = ManagerFrame(self.container, self.dm, self.show_frame)

        self.show_frame("learn")

    def on_global_enter(self, event):
        """Обработка Enter на уровне главного окна"""
        # Не обрабатывать Enter если фокус на поле ввода в менеджере
        if hasattr(self, '_current_frame') and self._current_frame == "manage":
            manager = self.frames.get("manage")
            if manager and (manager.entry_en.focus_get() == manager.entry_en or 
                           manager.entry_ru.focus_get() == manager.entry_ru):
                return  # Позволить Enter работать в полях ввода
        self.on_action()
        return "break"  # Предотвратить дальнейшую обработку

    def on_global_right(self, event):
        """Обработка стрелки вправо на уровне главного окна"""
        self.on_next()
        return "break"  # Предотвратить дальнейшую обработку

    def on_action(self):
        """Вызвать действие текущего фрейма"""
        if self._current_frame == "learn":
            learn_frame = self.frames.get("learn")
            if learn_frame:
                learn_frame.on_action()

    def on_next(self):
        """Перейти к следующему слову"""
        if self._current_frame == "learn":
            learn_frame = self.frames.get("learn")
            if learn_frame:
                learn_frame.load_new_word()

    def update_nav_stats(self):
        learned = self.dm.get_learned_count()
        total = self.dm.get_total_count()
        percent = (learned / total * 100) if total > 0 else 0
        self.nav_stats.config(text=f"📊 Прогресс: {learned}/{total} ({percent:.1f}%)")

    def show_frame(self, name):
        if name in self.frames:
            self.frames["learn"].pack_forget()
            self.frames["manage"].pack_forget()
        
            self.frames[name].pack(fill=tk.BOTH, expand=True)
            self._current_frame = name  # Отслеживаем текущий фрейм
        
            if name == "learn":
                self.btn_learn.config(state=tk.DISABLED, bg=COLORS['primary_light'], fg=COLORS['primary_dark'])
                self.btn_manage.config(state=tk.NORMAL, bg=COLORS['primary'], fg='white')
                self.frames["learn"].update_learned_label()
            else:
                self.btn_learn.config(state=tk.NORMAL, bg=COLORS['primary'], fg='white')
                self.btn_manage.config(state=tk.DISABLED, bg=COLORS['primary_light'], fg=COLORS['primary_dark'])
                self.frames["manage"].refresh_list()
        
            self.update_nav_stats()

if __name__ == "__main__":
    root = tk.Tk()
    
    style = ttk.Style()
    style.theme_use('clam')
    style.configure("Modern.TButton",
                   font=FONT_BUTTON,
                   background=COLORS['primary'],
                   foreground='white',
                   padding=10)
    style.map("Modern.TButton",
             background=[('active', COLORS['primary_dark']),
                        ('disabled', '#BDC3C7')])
    
    app = VocabularyApp(root)
    root.mainloop()
