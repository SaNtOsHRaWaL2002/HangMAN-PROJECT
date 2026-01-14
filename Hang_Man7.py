import random

word_list = ['apple', 'banana', 'orange', 'lemon', 'grapes']
secret = random.choice(word_list)

# display holds revealed letters or '_' for hidden
display = ["_"] * len(secret)

max_lives = 6
lives = max_lives
guessed = set()

def render_human(display_list):
    # human-friendly spaced string: "_ p p _ e"
    return " ".join(display_list)

def render_dot(display_list):
    # compact dot-separated form using • for hidden: "• . p . p . •"
    parts = [(ch if ch != "_" else "•") for ch in display_list]
    return " . ".join(parts)

while True:
    print("\nWord:", render_human(display))
    print("Dot view:", render_dot(display))
    print(f"Lives: {lives}  " + "❤️" * lives + "🖤" * (max_lives - lives))
    print("Guessed:", ", ".join(sorted(guessed)) if guessed else "None")

    guess = input("Guess a letter (or the whole word): ").strip().lower()
    if not guess:
        print("Enter a letter or word.")
        continue

    # guess whole word
    if len(guess) > 1:
        if guess == secret:
            print("🎉 Correct! The word was:", secret)
            break
        else:
            lives -= 1
            print("❌ Wrong word guess.")
    else:
        if not guess.isalpha():
            print("Enter a valid letter.")
            continue
        if guess in guessed:
            print("Already guessed.")
            continue

        guessed.add(guess)
        if guess in secret:
            for i, ch in enumerate(secret):
                if ch == guess:
                    display[i] = guess
            print(f"✅ Good guess: '{guess}'")
        else:
            lives -= 1
            print(f"❌ No '{guess}' in the word.")

    if "_" not in display:
        print("\nWord:", render_human(display))
        print("🎉 You win! The word was:", secret)
        break
    if lives <= 0:
        print("\n💀 Out of lives. The word was:", secret)
        break