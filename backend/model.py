import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load the CSV
products_df = pd.read_csv('data/products.csv')

# Combine name + category for recommendations since there's no description
products_df['text'] = products_df['name'].fillna('') + ' ' + products_df['category'].fillna('')

# Build TF-IDF matrix once on startup
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(products_df['text'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def get_recommendations(product_id: int, top_n: int = 5):
    """Return top_n similar products for given product_id"""
    try:
        idx = products_df.index[products_df['id'] == product_id].tolist()[0]
    except IndexError:
        raise ValueError("Product not found")

    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1] # skip itself

    product_indices = [i[0] for i in sim_scores]
    return products_df.iloc[product_indices].to_dict('records')