from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json

app = FastAPI()

# Add this CORS block right after app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data
with open('products.json', 'r') as f:
    products = json.load(f)

df = pd.DataFrame(products)

# Create combined features for similarity
df['combined_features'] = df['category'] + ' ' + df['description'] + ' ' + df['name']

# TF-IDF Vectorization
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df['combined_features'])

# Compute cosine similarity
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Map product IDs to indices
indices = pd.Series(df.index, index=df['id']).drop_duplicates()

@app.get("/")
def read_root():
    return {"message": "ShopSmart API is running"}

@app.get("/products")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = df[df['id'] == product_id]
    if product.empty:
        raise HTTPException(status_code=404, detail="Product not found")
    return product.to_dict('records')[0]

@app.get("/recommend/{product_id}")
def get_recommendations(product_id: int, top_n: int = 5):
    if product_id not in indices:
        raise HTTPException(status_code=404, detail="Product not found")

    idx = indices[product_id]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1] # Exclude itself
    product_indices = [i[0] for i in sim_scores]

    return df.iloc[product_indices].to_dict('records')