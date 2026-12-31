from shorthand_expander import (
    add_abbreviation,
    expand_note,
    find_unknown,
    load_abbreviations,
    save_abbreviations,
)


def main() -> None:
    """Run the shorthand expander menu."""
    abbreviations = load_abbreviations()

    while True:
        print("\n1. Expand a note")
        print("2. Add an abbreviation")
        print("3. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            note = input("Write your note here: ")
            print(f"The note you provided is {expand_note(note, abbreviations)}")
            unknown_abbr = find_unknown(note, abbreviations)

            if unknown_abbr:
                print(f"Unknown abbreviations: {', '.join(unknown_abbr)}")

        elif choice == "2":
            abbr = input("Enter an abbreviation: ").strip()

            overwrite = False
            if abbr in abbreviations:
                answer = input(f"{abbr} already means '{abbreviations[abbr]}'. Overwrite? (y/n) ")
                overwrite = answer.strip().lower() == "y"
                if not overwrite:
                    print(f"Kept: {abbr} = {abbreviations[abbr]}")
                    continue

            meaning = input(f"What is the meaning of {abbr}: ").strip()

            

            if add_abbreviation(abbreviations, abbr, meaning, overwrite=overwrite):
                save_abbreviations(abbreviations)
                print(f"Added: {abbr} = {meaning}")
            else:
                print("Not added.")

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()