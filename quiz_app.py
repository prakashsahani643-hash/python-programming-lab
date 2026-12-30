"""BCA practice quiz. Run with python quiz_app.py (Python 3.8+)."""

import random

# Each entry contains a question, the correct answer, three alternatives and a hint.
QUESTIONS = {
    "Python": [
        ("What does 17 // 5 return?", "3", ("2", "3.4", "4"),
         "Floor division rounds the quotient down."),
        ("Which collection stores key-value pairs?", "dict", ("tuple", "list", "set"),
         "A dictionary maps each key to a value."),
        ("What is 'Python'[1:4]?", "yth", ("Pyt", "ytho", "tho"),
         "The slice includes indices 1, 2 and 3, excluding index 4."),
        ("Which list method adds one item at the end?", "append", ("pop", "sort", "remove"),
         "append adds an item while pop removes one."),
        ("What does len(set([2, 2, 5])) return?", "2", ("1", "3", "5"),
         "A set keeps only distinct elements, here 2 and 5."),
    ],
    "DBMS": [
        ("Which term means a minimal super key?", "Candidate key",
         ("Foreign key", "Composite key", "Partial key"),
         "Removing any attribute from a candidate key loses uniqueness."),
        ("Which clause filters groups after aggregation?", "HAVING",
         ("WHERE", "ORDER BY", "FROM"),
         "WHERE filters rows before grouping. HAVING filters groups."),
        ("Which join preserves unmatched left rows but excludes unmatched right rows?", "LEFT JOIN",
         ("INNER JOIN", "RIGHT JOIN", "FULL OUTER JOIN"),
         "A left join fills missing right-side values with NULL."),
        ("Which ACID property makes a transaction all-or-nothing?", "Atomicity",
         ("Consistency", "Isolation", "Durability"),
         "All changes in a transaction succeed together or are rolled back."),
        ("Which SQL command removes a table definition?", "DROP TABLE",
         ("DELETE FROM", "TRUNCATE TABLE", "UPDATE"),
         "DROP TABLE removes the table itself, including its definition."),
    ],
}


def choose(prompt, valid):
    while True:
        choice = input(prompt).strip().upper()
        if choice in valid:
            return choice
        print("Choose one of:", ", ".join(valid))


def play(questions):
    mistakes = []
    for number, (question, answer, others, hint) in enumerate(
            random.sample(questions, len(questions)), start=1):
        options = [answer, *others]
        random.shuffle(options)
        choices = dict(zip("ABCD", options))
        print(f"\n{number}/{len(questions)}  {question}")
        for letter, option in choices.items():
            print(f"  {letter}. {option}")
        selected = choices[choose("Answer: ", choices)]
        if selected == answer:
            print("Correct!")
        else:
            mistakes.append((question, selected, answer, hint))
            print("Incorrect.")

    score = len(questions) - len(mistakes)
    print(f"\nScore: {score}/{len(questions)} ({score / len(questions):.0%})")
    if mistakes:
        print("\nReview your mistakes")
        for question, selected, answer, hint in mistakes:
            print(f"\n{question}\nYour answer: {selected}\nCorrect answer: {answer}\n{hint}")
    return score


def main():
    print("BCA Practice Quiz")
    topics = {**QUESTIONS, "Mixed": QUESTIONS["Python"] + QUESTIONS["DBMS"]}
    while True:
        print()
        menu = {}
        for number, (topic, questions) in enumerate(topics.items(), start=1):
            menu[str(number)] = questions
            print(f"{number}. {topic} ({len(questions)} questions)")
        print("0. Exit")
        choice = choose("Select a topic: ", ["0", *menu])
        if choice == "0":
            return
        play(menu[choice])


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz ended.")
