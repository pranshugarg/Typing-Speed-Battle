import random
import os

WORD_LIST_FILE = 'words.txt'

# Fallback word list if library not available
FALLBACK_WORDS = [
    "apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew",
    "kiwi", "lemon", "mango", "orange", "peach", "pear", "quince", "raspberry",
    "strawberry", "tangerine", "watermelon", "apricot", "blueberry", "cranberry",
    "dragonfruit", "elder", "gooseberry", "huckleberry", "jackfruit", "kumquat",
    "lime", "mulberry", "nectarine", "olive", "papaya", "plum", "pomegranate",
    "rambutan", "soursop", "starfruit", "tomato", "ugli", "vanilla", "wolfberry",
    "yuzu", "zucchini", "avocado", "broccoli", "carrot", "daikon", "eggplant",
    "fennel", "garlic", "horseradish", "jalapeno", "kale", "lettuce", "mushroom",
    "onion", "parsnip", "quinoa", "radish", "spinach", "turnip", "yam", "zucchini",
    "almond", "cashew", "chestnut", "hazelnut", "macadamia", "pecan", "pistachio",
    "walnut", "acorn", "beech", "cedar", "dogwood", "elm", "fir", "ginkgo",
    "hickory", "juniper", "larch", "maple", "oak", "pine", "spruce", "willow",
    "zebrawood", "bamboo", "cactus", "fern", "ivy", "jasmine", "lily", "orchid",
    "rose", "tulip", "violet", "wisteria", "xerophyte", "yarrow", "zinnia",
    # Additional words to make 200
    "abacus", "balloon", "candle", "dolphin", "elephant", "feather", "garden", "hammer",
    "island", "jungle", "kitten", "lantern", "mountain", "notebook", "octopus", "pencil",
    "quartz", "rainbow", "sunset", "turtle", "umbrella", "vulture", "whale", "xylophone",
    "yacht", "zebra", "antelope", "butterfly", "crocodile", "diamond", "eagle", "flamingo",
    "giraffe", "hedgehog", "iguana", "jellyfish", "koala", "lobster", "monkey", "nightingale",
    "ostrich", "penguin", "quetzal", "raccoon", "seahorse", "tiger", "unicorn", "viper",
    "wombat", "xenon", "yak", "zephyr", "accordion", "barbecue", "cucumber", "dandelion",
    "espresso", "fountain", "gazelle", "harmonica", "iceberg", "jigsaw", "kangaroo", "lighthouse",
    "magnolia", "narwhal", "obelisk", "panther", "quasar", "rhinoceros", "symphony", "triceratops",
    "ukulele", "volcano", "wolverine", "xanthe", "yew", "zircon", "algorithm", "bacterium",
    "catalyst", "dynamics", "ecosystem", "fission", "galaxy", "helix", "infinity", "junction",
    "kinetic", "luminance", "molecule", "nebula", "oscillation", "photon", "quantum", "resonance",
    "spectrum", "turbine", "universe", "velocity", "wavelength", "xenophobia", "yield", "zenith"
]

def generate_word_list():
    """Generate a list of 200 meaningful words."""
    try:
        from english_words import get_english_words_set
        words = list(get_english_words_set(['web2'], lower=True))
        # Filter for meaningful words: perhaps length between 4 and 10, no proper nouns, etc.
        filtered_words = [w for w in words if 4 <= len(w) <= 10 and w.islower()]
        random.shuffle(filtered_words)
        return filtered_words[:200]
    except ImportError:
        # Use fallback
        random.shuffle(FALLBACK_WORDS)
        return FALLBACK_WORDS[:200]

def categorize_words(words):
    """Categorize words into easy, medium, hard based on length."""
    # Sort by length
    sorted_words = sorted(words, key=len)
    n = len(sorted_words) // 3
    easy = sorted_words[:n]
    medium = sorted_words[n:2*n]
    hard = sorted_words[2*n:]
    return {
        'easy': easy,
        'medium': medium,
        'hard': hard
    }

def load_words():
    """Load words from file or generate if not exists, return categorized dict."""
    if os.path.exists(WORD_LIST_FILE):
        with open(WORD_LIST_FILE, 'r') as f:
            words = [line.strip() for line in f if line.strip()]
    else:
        words = generate_word_list()
        with open(WORD_LIST_FILE, 'w') as f:
            for word in words:
                f.write(word + '\n')
    return categorize_words(words)

if __name__ == "__main__":
    word_dict = load_words()
    for level, words in word_dict.items():
        print(f"{level.capitalize()}: {len(words)} words")