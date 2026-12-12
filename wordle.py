import random


WORD_LIST = [
    "anchor", "banana", "bottle", "branch", "castle", "circle",
    "cloudy", "coffee", "corner", "cotton", "dragon", "forest",
    "garden", "gentle", "global", "golden", "helmet", "island",
    "jacket", "kitten", "laptop", "lemony", "little", "market",
    "monkey", "orange", "planet", "purple", "rabbit", "rocket",
    "silver", "sister", "stone", "sunny", "table", "tiger",
    "turtle", "window", "winter", "yellow",
]

KEYBOARD_ROWS = ("QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM")


def create_six_letter_word_list():
    return [word.lower() for word in WORD_LIST if len(word) == 6]


def welcome_user():
    print("+" + "-" * 42 + "+")
    print("|" + "WORDLE".center(42) + "|")
    print("|" + "Guess the 6-letter word in 6 tries.".center(42) + "|")
    print("+" + "-" * 42 + "+")
    print(" [A] correct spot   (A) wrong spot")
    print(" -A- not in word     A  not guessed")


def get_random_word(word_list):
    return random.choice(word_list).lower()


def evaluate_guess(random_word, user_guess):
    random_word = random_word.lower()
    user_guess = user_guess.lower()
    result = ["gray"] * len(random_word)
    remaining_letters = {}

    for index, letter in enumerate(random_word):
        if user_guess[index] == letter:
            result[index] = "green"
        else:
            remaining_letters[letter] = remaining_letters.get(letter, 0) + 1

    for index, letter in enumerate(user_guess):
        if result[index] == "green":
            continue
        if remaining_letters.get(letter, 0) > 0:
            result[index] = "yellow"
            remaining_letters[letter] -= 1

    return result


def check_guess(random_word, user_guess):
    result = evaluate_guess(random_word, user_guess)
    return all(status == "green" for status in result)


def format_letter(letter, status):
    if status == "green":
        return f"[{letter}]"
    if status == "yellow":
        return f"({letter})"
    if status == "gray":
        return f"-{letter}-"
    return f" {letter} "


def display_board(random_word, guesses):
    print("\nGUESS BOARD")
    print("    |" + "|".join(f" {position} " for position in range(1, 7)) + "|")
    divider = "----+" + "+".join("---" for _ in range(6)) + "+"
    print(divider)

    for attempt in range(6):
        if attempt < len(guesses):
            guess = guesses[attempt]
            result = evaluate_guess(random_word, guess)
            tiles = [
                format_letter(letter, status)
                for letter, status in zip(guess.upper(), result)
            ]
        else:
            tiles = ["   "] * 6
        print(f" {attempt + 1}  |" + "|".join(tiles) + "|")

    letter_statuses = {}
    status_priority = {"gray": 1, "yellow": 2, "green": 3}
    for guess in guesses:
        for letter, status in zip(guess.upper(), evaluate_guess(random_word, guess)):
            previous = letter_statuses.get(letter)
            if previous is None or status_priority[status] > status_priority[previous]:
                letter_statuses[letter] = status

    print("\nLETTER KEYBOARD")
    for row, indent in (("QWERTYUIOP", 0), ("ASDFGHJKL", 1), ("ZXCVBNM", 2)):
        offset = " " * (indent * 4 + 2)
        border = offset + "+" + "+".join("---" for _ in row) + "+"
        keys = [
            format_letter(letter, letter_statuses.get(letter))
            for letter in row
        ]
        print(border)
        print(offset + "|" + "|".join(keys) + "|")
        print(border)
    print()


def play():
    welcome_user()
    word_list = create_six_letter_word_list()
    random_word = get_random_word(word_list)
    guesses = []
    display_board(random_word, guesses)

    for attempt in range(1, 7):
        while True:
            guess = input(f"Guess {attempt}/6 > ").strip().lower()
            if len(guess) == 6 and guess.isascii() and guess.isalpha():
                break
            print("Please enter exactly 6 letters (A-Z).")

        guesses.append(guess)
        display_board(random_word, guesses)
        if check_guess(random_word, guess):
            print(f"You got it in {attempt} {'guess' if attempt == 1 else 'guesses'}!")
            return

    print(f"Game over! The word was {random_word.upper()}.")


def play_gui():
    import tkinter as tk

    colors = {
        "green": "#6aaa64",
        "yellow": "#c9b458",
        "gray": "#787c7e",
        "unused": "#d3d6da",
    }

    root = tk.Tk()
    root.title("Wordle")
    root.resizable(False, False)
    root.configure(bg="white")

    random_word = get_random_word(create_six_letter_word_list())
    guesses = []
    game_over = False
    round_animating = False
    guess_text = tk.StringVar()
    message_text = tk.StringVar(value="Guess the 6-letter word.")
    tiles = []
    key_buttons = {}

    tk.Label(
        root,
        text="WORDLE",
        font=("Arial", 24, "bold"),
        bg="white",
        fg="#1a1a1b",
    ).pack(pady=(18, 2))
    tk.Label(
        root,
        text="Guess the 6-letter word in 6 tries",
        font=("Arial", 11),
        bg="white",
        fg="#565758",
    ).pack(pady=(0, 8))
    tk.Label(
        root,
        text="Green: correct    Yellow: misplaced    Gray: absent",
        font=("Arial", 10),
        bg="white",
        fg="#565758",
    ).pack(pady=(0, 12))

    board = tk.Frame(root, bg="white")
    board.pack()
    for row in range(6):
        tile_row = []
        for column in range(6):
            tile = tk.Label(
                board,
                text="",
                width=4,
                height=2,
                font=("Arial", 16, "bold"),
                bg="white",
                fg="white",
                relief="solid",
                bd=1,
                highlightthickness=0,
            )
            tile.grid(row=row, column=column, padx=3, pady=3)
            tile_row.append(tile)
        tiles.append(tile_row)

    message = tk.Label(
        root,
        textvariable=message_text,
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#1a1a1b",
        height=2,
    )
    message.pack(pady=(6, 4))

    input_row = tk.Frame(root, bg="white")
    input_row.pack(pady=4)
    guess_entry = tk.Entry(
        input_row,
        textvariable=guess_text,
        width=10,
        justify="center",
        font=("Arial", 16, "bold"),
    )
    guess_entry.pack(side="left", padx=5)
    validate_length = root.register(lambda value: len(value) <= 6)
    guess_entry.configure(
        validate="key",
        validatecommand=(validate_length, "%P"),
    )

    def update_keyboard():
        letter_statuses = {}
        priority = {"gray": 1, "yellow": 2, "green": 3}
        for guess in guesses:
            for letter, status in zip(
                guess.upper(), evaluate_guess(random_word, guess)
            ):
                if priority[status] > priority.get(letter_statuses.get(letter), 0):
                    letter_statuses[letter] = status

        for letter, button in key_buttons.items():
            status = letter_statuses.get(letter)
            color = colors.get(status, colors["unused"])
            button.config(
                bg=color,
                activebackground=color,
                fg="white" if status else "#1a1a1b",
            )

    def set_controls_enabled(enabled):
        state = "normal" if enabled else "disabled"
        guess_entry.config(state=state)
        submit_button.config(state=state)
        backspace_button.config(state=state)
        for button in key_buttons.values():
            button.config(state=state)

    def submit_guess():
        nonlocal game_over, round_animating
        if game_over or round_animating:
            return

        guess = guess_text.get().strip().lower()
        if len(guess) != 6 or not guess.isascii() or not guess.isalpha():
            message_text.set("Enter exactly 6 letters (A-Z).")
            return

        guesses.append(guess)
        guess_text.set("")
        round_animating = True
        set_controls_enabled(False)
        message_text.set("Checking your guess...")

        row = len(guesses) - 1
        result = evaluate_guess(random_word, guess)

        def reveal_tile(column):
            if column == 6:
                finish_turn()
                return

            tile = tiles[row][column]
            tile.config(
                text=guess[column].upper(),
                bg="white",
                fg="#1a1a1b",
                font=("Arial", 9, "bold"),
                relief="solid",
            )

            def settle_tile():
                tile.config(
                    bg=colors[result[column]],
                    fg="white",
                    font=("Arial", 16, "bold"),
                    relief="flat",
                )
                root.after(100, lambda: reveal_tile(column + 1))

            root.after(80, settle_tile)

        def finish_turn():
            nonlocal game_over, round_animating
            update_keyboard()
            round_animating = False

            if check_guess(random_word, guess):
                count = len(guesses)
                message_text.set(
                    f"You got it in {count} {'guess' if count == 1 else 'guesses'}!"
                )
                game_over = True
            elif len(guesses) == 6:
                message_text.set(f"Game over! The word was {random_word.upper()}.")
                game_over = True
            else:
                message_text.set(f"{6 - len(guesses)} guesses remaining.")

            set_controls_enabled(not game_over)
            if not game_over:
                guess_entry.focus_set()

        reveal_tile(0)

    def add_letter(letter):
        if not game_over and not round_animating and len(guess_text.get()) < 6:
            guess_text.set(guess_text.get() + letter.lower())

    def remove_letter():
        if not game_over and not round_animating:
            guess_text.set(guess_text.get()[:-1])

    submit_button = tk.Button(
        input_row,
        text="Enter",
        command=submit_guess,
        font=("Arial", 10, "bold"),
        padx=8,
    )
    submit_button.pack(side="left", padx=5)
    root.bind("<Return>", lambda _event: submit_guess())

    keyboard = tk.Frame(root, bg="white")
    keyboard.pack(pady=(8, 18))
    for row_index, row in enumerate(KEYBOARD_ROWS):
        row_frame = tk.Frame(keyboard, bg="white")
        row_frame.pack(pady=2)
        for letter in row:
            button = tk.Button(
                row_frame,
                text=letter,
                width=3,
                height=2,
                command=lambda key=letter: add_letter(key),
                font=("Arial", 10, "bold"),
                bg=colors["unused"],
                fg="#1a1a1b",
                relief="flat",
            )
            button.pack(side="left", padx=2)
            key_buttons[letter] = button

        if row_index == 2:
            backspace_button = tk.Button(
                row_frame,
                text="Back",
                command=remove_letter,
                font=("Arial", 9, "bold"),
                padx=4,
            )
            backspace_button.pack(side="left", padx=(6, 2))

    guess_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    play_gui()
