"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    Using models to predict what languge a unknown language is in.

Assignment Information:
    Assignment:     py4 ind 2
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
#la;djkfal;ksjrfl;kasdjflk;asjfl;kasjfaklsfjl;kmxcz,jvlkasdjfaoipsdufoiautrwopeiutoipadxufoiasufoiasufaoiufaoiufaoipdufpoaisufiaposufaopsiufapoisufaopiufpaofuaopiufaoipufaoipsufaosipdfuaosiufaosipdufaoisdfuoaisdufsaidljfalksjflaksjfalk;sjfalis;ufj8iosaujfioxhjvkzxclhvkjasdhfgiupaweyhfiakpschfioasefyuheawiopufadosi[fuwoae[iuroapsidfjalks;dfhjasoipufhaosipdfasdpoifhso]]


import matplotlib.pyplot as plt
from py4_ind_1_kuo149 import clean_text, create_models, create_n_gram, normalize_n_gram, save_to_csv
import csv
from pathlib import Path

def load_from_csv(n):
    models = {}
    for file in Path('models').iterdir():
        if file.suffix != '.csv':
            continue
        language = file.stem.replace('py4_ind_1_', '')
        grams = {}
        with open(file, 'r', encoding = 'utf-8') as f:
            reader = csv.reader(f)
            next(reader)  # skip the header row
            for row in reader:
                if row[0] == str(n):
                    grams[row[1]] = float(row[2])
        models[language] = grams
    return models

def n_gram_dist(unknown, known):
    total = 0.0
    for gram in unknown:
        total += abs(known.get(gram, 0) - unknown[gram])
    for gram in known:
        if gram not in unknown:
            total += known[gram]
    return total

def score_language(known_models, unknown_model):
    scores = {}
    for language, model in known_models.items():
        scores[language] = n_gram_dist(unknown_model, model)
    return scores

def plot_language_scores(scores, name, n):
    languages = list(scores.keys())
    distances = list(scores.values())
    fig, ax = plt.subplots()
    ax.bar(languages, distances)
    ax.set_title(f"{name} {n}-gram Language Scores")
    ax.set_xlabel("Language")
    ax.set_ylabel("Total Difference")
    ax.tick_params(axis='x', rotation=45)
    fig.tight_layout()
    plt.show()

def main():
    folder = Path('unknown_texts')
    files = sorted(f for f in folder.iterdir() if f.suffix == '.txt')
    names = [f.stem.replace('sample_', '') for f in files]

    print("Unknown Language File Options")
    
    for i, name in enumerate(names, start=1):
        print(f"  {i}. {name}")
    choice = input("Select a file to analyze: ")
    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(names):
        print("Invalid selection.")
        return
    choice2 = input("Select an n-gram size (1-5): ")
    if not choice2.isdigit() or int(choice2) < 1 or int(choice2) > 5:
        print("Invalid n-gram size.")
        return
    idx = int(choice) - 1
    n = int(choice2)
    with open(files[idx], 'r', encoding='utf-8') as file:
        text = file.read()
    cleaned_text = clean_text(text)
    unknown_model = normalize_n_gram(create_n_gram(n, cleaned_text))
    known = load_from_csv(n)
    scores = score_language(known, unknown_model)
    best = min(scores, key=scores.get)
    print(f"The best language match for {names[idx]} using {n}-grams is the {best} model.")
    plot_language_scores(scores, names[idx], n)
 

if __name__ == "__main__":
    main()
