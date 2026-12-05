# COS 101 Assignment: NAIJA TRANSLATION

import tkinter as tk
from tkinter import ttk

# ==============================
# HAUSA DICTIONARY
# ==============================

hausa_dictionary = {
    "zo": "come",
    "je": "go",
    "ci": "eat",
    "sha": "drink",
    "bacci": "sleep",
    "sani": "know",
    "gida": "house",
    "ruwa": "water",
    "abinci": "food",
    "wuta": "fire",
    "mota": "car",
    "kirki": "good",
    "maka": "school",
    "kudi": "money",
    "yau": "today",
    "gobe": "tomorrow",
    "kifi": "fish",
    "nama": "meat",
    "doki": "horse",
    "uwa": "mother"
}

# ==============================
# YORUBA DICTIONARY
# ==============================

yoruba_dictionary = {
    "wa": "come",
    "lọ": "go",
    "jẹ": "eat",
    "mu": "drink",
    "sùn": "sleep",
    "mọ": "know",
    "ile": "house",
    "omi": "water",
    "ounjẹ": "food",
    "iná": "fire",
    "ọkọ": "car",
    "dara": "good",
    "ile-iwe": "school",
    "owo": "money",
    "loni": "today",
    "ola": "tomorrow",
    "ẹja": "fish",
    "eran": "meat",
    "ẹṣin": "horse",
    "iya": "mother"
}

# ==============================
# IGALA DICTIONARY
# ==============================

igala_dictionary = {
    "lẹ": "come",
    "lọ": "go",
    "jẹ": "eat",
    "mu": "drink",
    "sun": "sleep",
    "mọ": "know",
    "ọgba": "house",
    "omi": "water",
    "unyin": "food",
    "ina": "fire",
    "moto": "car",
    "ọma": "good",
    "uwewe": "school",
    "owo": "money",
    "loni": "today",
    "ọjọ": "tomorrow",
    "eja": "fish",
    "eran": "meat",
    "ejin": "horse",
    "iye": "mother"
}

# ==============================
# TIV DICTIONARY
# ==============================

tiv_dictionary = {
    "za": "come",
    "gher": "go",
    "ya": "eat",
    "nom": "drink",
    "ve": "sleep",
    "fa": "know",
    "ye": "house",
    "mnger": "water",
    "yam": "food",
    "usu": "fire",
    "moto": "car",
    "eren": "good",
    "sukuru": "school",
    "iniav": "money",
    "heny": "today",
    "uern": "tomorrow",
    "iior": "fish",
    "nam": "meat",
    "kpentu": "horse",
    "namen": "mother"
}

# ==============================
# IGBO DICTIONARY
# ==============================

igbo_dictionary = {
    "bia": "come",
    "ga": "go",
    "rie": "eat",
    "ṅụọ": "drink",
    "nara": "sleep",
    "mara": "know",
    "ụlọ": "house",
    "mmiri": "water",
    "nri": "food",
    "oku": "fire",
    "ugbo": "car",
    "oma": "good",
    "akwụkwọ": "school",
    "ego": "money",
    "taata": "today",
    "echi": "tomorrow",
    "azụ": "fish",
    "anụ": "meat",
    "nyịnya": "horse",
    "nne": "mother"
}

# ==============================
# COMBINE ALL DICTIONARIES
# ==============================

dictionaries = {
    "Hausa": hausa_dictionary,
    "Yoruba": yoruba_dictionary,
    "Igala": igala_dictionary,
    "Tiv": tiv_dictionary,
    "Igbo": igbo_dictionary
}

# ==============================
# TRANSLATION FUNCTION
# ==============================

def translate_word():
    language = language_choice.get()
    word = word_entry.get().strip()

    if not word:
        result_label.config(
            text="Please enter a word first.",
            fg="#b45309"
        )
        return

    selected_dictionary = dictionaries[language]

    translation = next(
        (
            meaning
            for native_word, meaning in selected_dictionary.items()
            if native_word.casefold() == word.casefold()
        ),
        None
    )

    if translation is None:
        result_label.config(
            text=f"'{word}' is not in the {language} dictionary.",
            fg="#b91c1c"
        )
    else:
        result_label.config(
            text=f"{word}  →  {translation}",
            fg="#15803d"
        )


# ==============================
# CLEAR FUNCTION
# ==============================

def clear_fields():
    word_entry.delete(0, tk.END)

    result_label.config(
        text="Your translation will appear here.",
        fg="#475569"
    )

    word_entry.focus_set()


# ==============================
# CREATE MAIN WINDOW
# ==============================

root = tk.Tk()
root.title("NAIJA TRANSLATION")
root.geometry("560x440")
root.minsize(460, 400)
root.configure(bg="#f1f5f9")


# ==============================
# WINDOW STYLE
# ==============================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TCombobox",
    padding=8,
    font=("Arial", 12)
)


# ==============================
# MAIN FRAME
# ==============================

main_frame = tk.Frame(
    root,
    bg="white",
    padx=35,
    pady=28,
    highlightbackground="#cbd5e1",
    highlightthickness=1
)

main_frame.pack(
    expand=True,
    fill="both",
    padx=25,
    pady=22
)


# ==============================
# APPLICATION TITLE
# ==============================

title_label = tk.Label(
    main_frame,
    text="NAIJA TRANSLATION",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#123b2a"
)

title_label.pack(pady=(0, 8))


subtitle_label = tk.Label(
    main_frame,
    text="Multilingual Dictionary",
    font=("Arial", 11),
    bg="white",
    fg="#64748b"
)

subtitle_label.pack(pady=(0, 22))


# ==============================
# LANGUAGE SELECTION
# ==============================

language_label = tk.Label(
    main_frame,
    text="Select a language",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#1e293b"
)

language_label.pack(anchor="w")

language_choice = tk.StringVar(value="Hausa")

language_menu = ttk.Combobox(
    main_frame,
    textvariable=language_choice,
    values=list(dictionaries.keys()),
    state="readonly"
)

language_menu.pack(
    fill="x",
    pady=(7, 18)
)


# ==============================
# WORD INPUT SECTION
# ==============================

word_label = tk.Label(
    main_frame,
    text="Enter a word in the selected language",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#1e293b"
)

word_label.pack(anchor="w")

word_entry = tk.Entry(
    main_frame,
    font=("Arial", 14),
    relief="solid",
    bd=1
)

word_entry.pack(
    fill="x",
    ipady=9,
    pady=(7, 16)
)

word_entry.bind(
    "<Return>",
    lambda event: translate_word()
)


# ==============================
# TRANSLATION RESULT
# ==============================

result_heading = tk.Label(
    main_frame,
    text="TRANSLATED WORD",
    font=("Arial", 10, "bold"),
    bg="white",
    fg="#64748b"
)

result_heading.pack(
    anchor="w",
    pady=(5, 5)
)

result_label = tk.Label(
    main_frame,
    text="Your translation will appear here.",
    font=("Arial", 13, "bold"),
    bg="#f8fafc",
    fg="#475569",
    wraplength=420,
    justify="center",
    padx=12,
    pady=15
)

result_label.pack(
    fill="x",
    pady=(0, 18)
)


# ==============================
# TRANSLATE BUTTON
# ==============================

translate_button = tk.Button(
    main_frame,
    text="TRANSLATE",
    command=translate_word,
    font=("Arial", 12, "bold"),
    bg="#166534",
    fg="white",
    activebackground="#14532d",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    pady=10
)

translate_button.pack(fill="x")


# ==============================
# CLEAR BUTTON
# ==============================

clear_button = tk.Button(
    main_frame,
    text="CLEAR",
    command=clear_fields,
    font=("Arial", 10, "bold"),
    bg="#e2e8f0",
    fg="#1e293b",
    relief="flat",
    cursor="hand2",
    pady=7
)

clear_button.pack(
    fill="x",
    pady=(8, 0)
)


# ==============================
# RUN APPLICATION
# ==============================

word_entry.focus_set()
root.mainloop()
