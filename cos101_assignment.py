# COS 101 Assignment: Multilingual Dictionary Program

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


def main():

    print("=== MULTILINGUAL TRANSLATION SYSTEM ===")

    while True:

        print("\nSelect a language to use:")
        print("a = Hausa")
        print("b = Yoruba")
        print("c = Igala")
        print("d = Tiv")
        print("e = Igbo")

        choice = input("\nEnter your choice (a/b/c/d/e): ").strip().lower()

        if choice == "a":
            selected_dict = hausa_dictionary
            lang_name = "Hausa"

        elif choice == "b":
            selected_dict = yoruba_dictionary
            lang_name = "Yoruba"

        elif choice == "c":
            selected_dict = igala_dictionary
            lang_name = "Igala"

        elif choice == "d":
            selected_dict = tiv_dictionary
            lang_name = "Tiv"

        elif choice == "e":
            selected_dict = igbo_dictionary
            lang_name = "Igbo"

        else:
            print("Invalid entry choice!")
            continue

        print(f"\n--- Loaded {lang_name} Dictionary ---")

        while True:

            word = input(
                f"Enter a {lang_name} word to translate: "
            ).strip().lower()

            if word in selected_dict:
                print(
                    f"Translation: '{word}' means "
                    f"'{selected_dict[word]}'"
                )

            else:
                print(
                    f"Sorry, we don't have '{word}' "
                    "in the dictionary."
                )

            again = input(
                "\nDo you want to translate another word? (yes/no): "
            ).strip().lower()

            if again == "yes":
                continue

            elif again == "no":
                break

            else:
                print("Invalid response. Please enter yes or no.")

        another_language = input(
            "\nDo you want to use another language? (yes/no): "
        ).strip().lower()

        if another_language == "no":
            print("\nThank you for using our Multilingual Dictionary!")
            break


if __name__ == "__main__":
    main()