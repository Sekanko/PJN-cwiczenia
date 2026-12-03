# Zadanie 2
# 1) Załaduj klucz Gemini API key
# 2) Stwórz funkcję wiki-search, która przyjmuje temat zapytania i zwraca krótki opis z wikipedii
# 3) Tworzymy Agenta LangChain sugerowany model="gemini-2.5-flash"
# 4) Agent korzysta z narzędzia jeśli nie zna odpowiedzi
# 5) Agent zwraca odpwiedź 

def run():
    import wikipedia
    from setting import llm

    user_inputs = [
        "Remind me to buy milk",
        "Tell me about Python programming",
        "Tell me about the Eiffel Tower"
    ]

    # Użwyam modelu zadefiniowanego przeze mnie w setting.py, żeby było 1 źródło dla wszytskich plików
    # Model wskazany przez Pana nie działał na moim planie api, dlatego wybrałem ten sugerowany w error message błędu
    # Inne zmiany, np. wersje bibliotek, powodowały błędy więc zmieniałem na takie które mi przechodziły

    from setting import llm
    from langchain_core.tools import tool
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_classic.agents import AgentExecutor, create_openai_tools_agent

    @tool("wiki-search")
    def wiki_search(topic):
        """Search for a topic on Wikipedia and return a summary"""
        return wikipedia.summary(topic)

    tools = [wiki_search]

    prompt = ChatPromptTemplate([
        ("system", "You are a helpful AI bot. You search for information on Wikipedia and return a summary"),
        ("user", "{question}"),
        MessagesPlaceholder("agent_scratchpad") 
    ])

    agent = create_openai_tools_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent = agent, 
                                   tools=tools, 
                                   verbose=True) 

    for user_input in user_inputs:
        response = agent_executor.invoke({"question": user_input})
        print("--------------------------------")
        print(f"User: {user_input}")
        print(f"LLM: {response}")
        print("--------------------------------")