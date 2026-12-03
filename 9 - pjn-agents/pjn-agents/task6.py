# Zadanie 3
# Utwórz agenta z dwoma narzędziami dostępnymi:
# - ładowarką pdfów
# - narzędzie do streszcznia tekstów (tu moze być inny llm, dowolnie)
# Agent dostaje pdf (przykłąd w folderze: example.pdf) i zwraca streszczoną wersję użytkownikowi

def run():
    from pathlib import Path
    from setting import llm
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_core.tools import tool
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
    from langchain_core.output_parsers import StrOutputParser

    user_request = "Please load and summarize the PDF file: example.pdf"

    @tool("load-pdf")
    def load_pdf(pdf_path):
        """Load a PDF file and return the content"""
        path = Path(pdf_path)

        if not path.exists():
            return f"File {pdf_path} does not exist"

        read_pdf = PyPDFLoader(pdf_path)
        docs = read_pdf.load()
        return "\n".join([doc.page_content for doc in docs])

    @tool("summarize-text")
    def summarize_text(text):
        """Summarize a text and return the summary"""
        summary_prompt = ChatPromptTemplate([
            ("system", "Summarize the text in a few sentences."),
            ("user", "{text}"),
        ])

        summary_chain = summary_prompt | llm | StrOutputParser()
        return summary_chain.invoke({"text": text})

    tools = [load_pdf, summarize_text]

    prompt = ChatPromptTemplate([
        ("system", "You are a helpful AI bot. You can load a PDF file and summarize the text for the users"),
        ("user", "{question}"),
        MessagesPlaceholder("agent_scratchpad") 
    ])

    agent = create_openai_tools_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent = agent, 
                                   tools=tools, 
                                   verbose=True) 

    response = agent_executor.invoke({"question": user_request})
    print(response["output"][0]["text"])