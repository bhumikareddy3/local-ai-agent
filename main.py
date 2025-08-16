from langchain_ollama.llms import OllamaLLM

from langchain.prompts import ChatPromptTemplate
from vector import retriever


model = OllamaLLM(model="llama3.2")

template= """
You are a helpful assistant. Answer the following question about  a pizza  restaurant
Here are some relevant reviews: {reviews}
here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain= prompt | model

while True:
    
    print("\n\n --------------------------------------------------------------------------------")
    question = input("Enter your question (q to quit): ") 
    print("\n\n")
    if question == "q":
        break
    reviews = retriever.invoke(question)
    results=chain.invoke({"reviews": reviews,"question": question})
    print(results)