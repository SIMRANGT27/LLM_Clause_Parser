from langchain_community.chat_models import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os 
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import FAISS

def chunk_splitter(text):

    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_text(text)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # creating knowledgebase to refer from 
    knowledgebase = FAISS.from_texts(chunks, embeddings)

    return knowledgebase


def clause_finder(pdf,policy_query):

    loader = PyMuPDFLoader(pdf)
    documents = loader.load()
    test_text=""

    for pages in documents:
        test_text += pages.page_content or ""
    #     print(doc.page_content[:1000])

    knowledgebase= chunk_splitter(test_text)
    os.environ["OPENAI_API_KEY"] = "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" 

    llm = ChatOpenAI(
            temperature=0,
            model = "gpt-3.5-turbo",  # You can use other models too
            openai_api_key = os.environ["OPENAI_API_KEY"],
            base_url="https://openrouter.ai/api/v1"  # This is key to using OpenRouter
            # openai_api_key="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"
        )
    prompt = ChatPromptTemplate.from_template(f"""
        Extract the following details from the user query:
        - age
        - gender
        - procedure
        - location
        - policy_duration

        Query: "{policy_query}"

        If a field is missing, use null.
        Also, strandadize the gender field by using Male/Female instead of M/F
        """)

    chain = prompt | llm
    response = chain.invoke({"policy_query": policy_query}).content
    
    retrieved_docs = knowledgebase.similarity_search(policy_query, k=3)
    retrieved_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
    
    # prompt2 = ChatPromptTemplate.from_template(f"""
    #     Using the provided Details in {response}, find the closest policy clause and return the policy clause by searching in the {retrieved_text}
    #     """)
    # chain2 = prompt2 | llm
    # response2 = chain2.invoke({ "response":response, "retrieved_text": retrieved_text}).content

    return retrieved_text

# Return a valid JSON object with these fields.
