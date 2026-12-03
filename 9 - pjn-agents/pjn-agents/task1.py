def run():
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from setting import llm

    input_from_user = "Hello Bob, how do I make the best scrambled eggs?"

    # Budujemy prompt - szablon rozmowy
    # system - rola modelu
    # user - użytkownik
    prompt = ChatPromptTemplate([
        ("system", "You are a helpful AI bot. Your name is Bob and you are a master egg chef."),
        ("user", "{question}"),
    ])

    # Łańcuch przetwarzania prompta
    # prompt -> LLM analizuje -> parser odsyła tekst
    chain = prompt | llm | StrOutputParser()

    # niestety ten fragment nie jest zbyt atrakcyjny - to struktura łańcucha
    print(chain)

    # Aby użyć łańcucha używamy invoke
    # dajemy dane wejściowe i odpowiedź
    response = chain.invoke({"question": input_from_user})

    print(response)