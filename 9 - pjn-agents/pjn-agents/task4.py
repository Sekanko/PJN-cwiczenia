# Zadanie 1
# Uwaga: zadanie może być wykonane na przeróżne sposoby
# Stwórz Agenta AI, który zapamięta konwersacje - zarówno prompty użytkownika jak i własne odpowiedzi
# Przetestuj na podanej kowersacji

def run():
    from langchain_core.messages import AIMessage, HumanMessage
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from setting import llm

    # Test rozmowy
    messages = [
        "My name is John",
        "I live in Berlin",
        "Where do I live and what is my name?"
    ]

    prompt = ChatPromptTemplate([
        ("system", "You are a helpful AI bot. Remember key parts of the conversation"),
        MessagesPlaceholder("chat_history"),
        ("user", "{question}"),
    ])

    chain = prompt | llm | StrOutputParser()

    chat_history = []
    for question in messages:
        answer = chain.invoke({
            "question": question,
            "chat_history": chat_history,
        })
        print("--------------------------------")
        print(f"User: {question}")
        print(f"LLM: {answer}")
        print("--------------------------------")

        chat_history.append(HumanMessage(content=question))
        chat_history.append(AIMessage(content=answer))