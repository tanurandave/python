"""
Recipe recommender: given a list of available ingredients, recommend recipes that match most ingredients.

Usage:
    python recipe_recommender.py --ingredients "eggs, milk, spinach"

Requires: (only stdlib)
"""
import argparse
import json
import os
from collections import Counter

DATA_FILE = os.path.join(os.path.dirname(__file__), 'recipes_sample.json')


def load_recipes(path=DATA_FILE):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def recommend(recipes, available, top=5):
    available_set = set(i.strip().lower() for i in available)
    scored = []
    for r in recipes:
        ing = set(x.lower() for x in r.get('ingredients', []))
        match = len(ing & available_set)
        score = match / (len(ing) or 1)
        scored.append((score, match, r))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return scored[:top]


def main():
    parser = argparse.ArgumentParser(description='Simple recipe recommender')
    parser.add_argument('--ingredients', required=True, help='Comma separated list of available ingredients')
    parser.add_argument('--top', type=int, default=5)
    args = parser.parse_args()
    recipes = load_recipes()
    available = [x.strip() for x in args.ingredients.split(',') if x.strip()]
    recs = recommend(recipes, available, top=args.top)
    if not recs:
        print('No recipes found')
        return
    for score, match, r in recs:
        print(f"{r['title']}: matched {match} ingredient(s) — score: {score:.2f}")


if __name__ == '__main__':
    main()
