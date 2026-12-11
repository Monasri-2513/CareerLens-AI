
from fastembed import TextEmbedding
from sklearn.metrics.pairwise import cosine_similarity

# Load the embedding model
model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


def generate_embeddings(text):
    """Convert text into numerical vectors."""

    if not text or not text.strip():
        return None

    embeddings = list(model.embed([text]))

    return embeddings[0].reshape(1, -1)


def calculate_similarity(text1, text2):
    """Calculate semantic similarity between two texts."""

    if not text1 or not text2:
        return 0.0

    embedding1 = generate_embeddings(text1)
    embedding2 = generate_embeddings(text2)

    similarity = cosine_similarity(
        embedding1,
        embedding2
    )[0][0]

    return round(float(similarity) * 100, 2)
