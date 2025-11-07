
import argparse
import pandas as pd
import os

DEFAULT_CSV = os.path.join(os.path.dirname(__file__), 'movies_sample.csv')


def recommend_by_genre(df, genre, top=5):
    mask = df['genres'].str.contains(genre, case=False, na=False)
    results = df[mask].sort_values('rating', ascending=False).head(top)
    return results


def recommend_top_rated(df, top=5):
    return df.sort_values('rating', ascending=False).head(top)


def main():
    parser = argparse.ArgumentParser(description='Simple movie recommender')
    parser.add_argument('--csv', default=DEFAULT_CSV, help='Path to movies CSV')
    parser.add_argument('--genre', help='Recommend by genre (e.g., Drama, Action)')
    parser.add_argument('--top', type=int, default=5)
    parser.add_argument('--by-rating', action='store_true', help='Recommend top rated movies')
    args = parser.parse_args()

    df = pd.read_csv(args.csv)
    if args.genre:
        recs = recommend_by_genre(df, args.genre, top=args.top)
    elif args.by_rating:
        recs = recommend_top_rated(df, top=args.top)
    else:
        recs = recommend_top_rated(df, top=args.top)

    if recs.empty:
        print('No recommendations found for those criteria.')
        return
    for i, row in recs.iterrows():
        print(f"{row['title']}  ({row['genres']}) - rating: {row['rating']}")


if __name__ == '__main__':
    main()
