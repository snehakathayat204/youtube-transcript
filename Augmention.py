from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

def Augmention(context, Question):
    llm = ChatGroq(model="llama-3.3-70b-versatile")
    parser = StrOutputParser()

    template = PromptTemplate(
        template="""
You are a helpful assistant.
Answer ONLY from the provided Transcript Context.
If the Context is insufficient, say "I don't know".

Context:
{Context}

Question:
{Question}
""",
        input_variables=["Context", "Question"]
    )

    chain = template | llm | parser
    result = chain.invoke({
        "Context": context,
        "Question": Question
    })

    return result



