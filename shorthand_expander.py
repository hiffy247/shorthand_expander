import json
import string

#Split punctuation from string

def split_punctuation(word:str) -> tuple[str, str]:
    """Split trailing punctuation from a word. Returns (word, punctuation)."""
    punctuation = ""
    while word and word[-1] in string.punctuation:
        punctuation = word[-1] + punctuation
        word = word[:-1]

    return word, punctuation


def expand_note(note: str, abbreviations: dict[str, str]) -> str:
    """Expand known abbreviations in a note. Unknown words are left unchanged."""
    expanded_words = []
    for word in note.split():
        core, punct = split_punctuation(word)
        if core in abbreviations:
            core = abbreviations[core]
        expanded_words.append(core + punct)
    return " ".join(expanded_words)


def find_unknown(note, abbreviations):
    unknown_words = []
    for word in note.split():
        core, _ = split_punctuation(word)
        if core not in abbreviations and core.isupper() and len(core) >= 2:
          unknown_words.append(core)
    return unknown_words
                 

def load_abbreviations(filename: str = "abbreviations.json") -> dict[str, str]:
    """Load abbreviations from a JSON file. Returns {} if the file doesn't exist."""
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_abbreviations(abbreviations: dict[str, str], filename: str = "abbreviations.json") -> None:
    """Save abbreviations to a JSON file."""
    with open(filename, "w") as file:
        json.dump(abbreviations, file, indent=4)


def add_abbreviation(abbreviations: dict[str, str], abbr: str, meaning: str, overwrite: bool = False) -> bool:
    """Add an abbreviation. Returns True if added, False if blank or already exists without overwrite."""
    stripped_abbr = abbr.strip()
    stripped_meaning = meaning.strip()

    if stripped_abbr == "" or stripped_meaning == "":
        return False

    if stripped_abbr in abbreviations and not overwrite:
        return False

    abbreviations[stripped_abbr] = stripped_meaning
    return True
  
