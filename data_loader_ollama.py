from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv
import ollama

load_dotenv()

# Use a local embedding model
EMBED_MODEL = "nomic-embed-text"
EMBED_DIM = 768  # (model-dependent, Qdrant collection must match)

splitter = SentenceSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

def load_and_chunk_pdf(path):
    docs = PDFReader().load_data(file=path)
    texts = [d.text for d in docs if getattr(d, "text", None)]
    chunks = []
    for t in texts:
        chunks.extend(splitter.split_text(t))
    return chunks


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Generate embeddings locally via Ollama."""
    embeddings = []
    for t in texts:
        response = ollama.embeddings(model=EMBED_MODEL, prompt=t)
        embeddings.append(response["embedding"])
    return embeddings
