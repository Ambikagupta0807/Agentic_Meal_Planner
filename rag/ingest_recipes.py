from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_postgres import PGVector

from core.config import VECTOR_DB_URI, embeddings

# step 1: har .md file load karo (ek recipe = ek document)
loader = DirectoryLoader('data/recipes', glob='*.md', loader_cls=TextLoader)
docs = loader.load()
print(f'loaded {len(docs)} recipes')

# step 2: embeddings banao aur Postgres me "recipes" collection me save karo
vector_store = PGVector.from_documents(
    documents=docs,
    embedding=embeddings,
    collection_name='recipes',
    connection=VECTOR_DB_URI,
    pre_delete_collection=True,
)
print('saved the recipes in Postgres (collection: recipes)')

# step 3: jaldi check ki search chal rahi hai
results = vector_store.similarity_search('spicy chicken dish', k=2)
print('\nsearch "spicy chicken dish":')
for r in results:
    print('-', r.page_content.splitlines()[0])