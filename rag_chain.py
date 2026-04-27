from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import config

class RAGChain:
    def __init__(self, vector_store):
        self.llm = ChatGroq(
            groq_api_key=config.GROQ_API_KEY,
            model_name=config.LLM_MODEL,
            temperature=config.TEMPERATURE
        )
        self.vector_store = vector_store
        
    def create_qa_chain(self):
        prompt_template = """You are a smart assistant. Answer based ONLY on the following context.
If you don't know the answer, say "I cannot find this information in the document."

Context: {context}

Question: {question}

Answer: """
        
        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_store.as_retriever(search_kwargs={"k": 3}),
            chain_type_kwargs={"prompt": PROMPT},
            return_source_documents=True
        )
        
        return qa_chain
    
    def answer(self, question):
        qa_chain = self.create_qa_chain()
        result = qa_chain.invoke({"query": question})
        
        return {
            "answer": result["result"],
            "source_documents": result.get("source_documents", [])
        }