from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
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
    
    # 4. Construct the chain using raw LCEL (avoiding langchain.chains)
    def format_docs(docs):
        return "\\n\\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return rag_chain
