from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def build_rag_chain(text: str):
    """
    Takes combined text (search results, scraped content, and report),
    splits it, indexes it in FAISS, and returns a RAG chain.
    """
    # 1. Split the text into manageable chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_text(text)
    
    # 2. Create Embeddings and Vector Store
    embeddings = MistralAIEmbeddings() # uses MISTRAL_API_KEY from environment
    vectorstore = FAISS.from_texts(splits, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    
    # 3. Create the LLM and RAG prompt
    llm = ChatMistralAI(model="ministral-8b-latest", temperature=0)
    
    system_prompt = (
        "You are a helpful research assistant. "
        "Use the following pieces of retrieved context to answer the user's question. "
        "If you don't know the answer or the context doesn't have it, just say that you don't know. "
        "Be detailed but concise."
        "\n\n"
        "Context:\n"
        "{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    # 4. Construct the chains
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    return rag_chain
