"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    cleaning text and making ngrams with python
Assignment Information:
    Assignment:     py4 ind 1
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           10/07/2026

Contributors:
    Name, login@purdue [repeat for each]

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

from pathlib import Path
import csv
import matplotlib.pyplot as plt


def clean_text(text):
    text = text.lower()
    str = ''
    for ch in text:
        if ch.isalpha() or ch == ' ':
            str += ch
    return str

def create_n_gram(n, text):
    n_gram = {}            # 1. an empty dictionary is created here
    for i in range(len(text) - n + 1):
        gram = text[i:i + n]
        n_gram[gram] = n_gram.get(gram, 0) + 1   # 2. the dictionary gets filled here
    return n_gram          # 3. the filled dictionary is handed back

def normalize_n_gram(n_gram):
    total = sum(n_gram.values())
    result = {}
    for gram, count in n_gram.items():
        freq = count / total
        if freq > 0.0005:
            result[gram] = freq
    return result

def create_models(text):
    models = {}
    for n in range(1, 6):
        models[str(n)] = normalize_n_gram(create_n_gram(n, text))
    return models

def save_to_csv(n_gram, language):
    with open(f"py4_ind_1_{language}.csv", 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['n', 'ngram', 'frequency']) #im writing it so good, akldjflakjflkajdfl;asjdflkajfl;kafjdl;kafj;lkafj;lkasflksadjfl;kasdjf
        for n in n_gram:
            for gram, freq in n_gram[n].items():
                writer.writerow([n, gram, freq])

def plot_top_k(models, language, k=10):
    fig, axs = plt.subplots(2, 3, figsize=(15, 10))

    row = 0
    col = 0

    for n in range(1, 6):
        ax = axs[row][col]

        n_gram = models[str(n)]

        top_ngrams = sorted(n_gram.items(), key=lambda x: x[1], reverse=True)
        top_ngrams = top_ngrams[:k]

        grams = []
        freqs = []
        for gram, freq in top_ngrams:
            grams.append(gram)
            freqs.append(freq)

        ax.bar(grams, freqs)
        ax.set_title(f"{language} {n}-grams")
        ax.set_xlabel(f"{n}-grams")
        ax.set_ylabel("Frequency")
        ax.tick_params(axis="x", rotation=45)

        col += 1
        # move to next row after 3 columns
        if col == 3:
            col = 0
            row += 1

    axs[1][2].axis("off")
    plt.tight_layout()
    plt.show()

def main():
    folder = Path('sample_texts')
    files = sorted(f for f in folder.iterdir() if f.suffix == '.txt')
    langs = [f.stem.replace('sample_', '') for f in files]
    while True:
        for i, lang in enumerate(langs, start = 1):
            print(f"{i}. {lang}")
        choice = input("Select a language to process (q to quit): ")
        if choice == 'q':
            break
        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(langs):
            print("Invalid selection.")
            continue
        idx = int(choice) - 1
        with open(files[idx], 'r', encoding='utf-8') as file:
            text = file.read()
        cleaned_text = clean_text(text)
        models = create_models(cleaned_text)
        save_to_csv(models, langs[idx])
        plot_top_k(models, langs[idx], 10)
        break 

if __name__ == "__main__":
    main()
