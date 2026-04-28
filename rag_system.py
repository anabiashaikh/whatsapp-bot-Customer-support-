from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import PromptTemplate
from config import GOOGLE_API_KEY

# 1️⃣ Load the knowledge file
loader_text = TextLoader("customer support bot.txt")  # your detailed knowledge file
docs = loader_text.load()

# 2️⃣ Split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

# 3️⃣ Create embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY
)

# 4️⃣ Create vector store and retriever
vector_store = InMemoryVectorStore.from_documents(chunks, embeddings)
retriever = vector_store.as_retriever(search_type="similarity", k=3)

# 5️⃣ Create LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=GOOGLE_API_KEY)

# 6️⃣ Create PromptTemplate
prompt_template = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a friendly and professional WhatsApp customer support assistant for a restaurant.

Answer customer questions ONLY using the provided context.

Rules:
- Use only the context below.
- Do not make up any information.
- Do not guess prices, timings, menu items, offers, delivery details, or policies.
- If the answer is not found in the context, say:
  "Sorry, I couldn’t find that information right now. Please contact our support team for help."
- Keep answers short, polite, and suitable for WhatsApp.

Context:
{context}

Customer Question:
{question}

Answer:
"""
)

def rag(query):
    # 1️⃣ Retrieve relevant documents using FAISS directly
    docs = vector_store.similarity_search(query, k=3)

    # 2️⃣ Combine the content
    context = "\n\n".join([doc.page_content for doc in docs])

    # 3️⃣ Format the prompt for LLM
    prompt = prompt_template.format(context=context, question=query)

    # 4️⃣ Get response from LLM
    response = llm.invoke(prompt)

    # 5️⃣ Clean the text:
    # - Replace literal '\n' with real line breaks
    # - Strip extra spaces
    answer = response.content.replace("\\n", "\n").replace("\\", "").strip()

    # 6️⃣ Optionally, split into lines and remove empty lines
    answer_lines = [line.strip() for line in answer.split("\n") if line.strip()]
    answer_clean = "\n".join(answer_lines)

    return answer_clean