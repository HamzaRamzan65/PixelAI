import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from prompts import PROMPTS

load_dotenv()

llm = ChatOpenAI(model=os.getenv("GPT_MODEL"), api_key = os.getenv("OPENAI_KEY"))

class TitleGenerator:

    def make_chat_title(self, question: str) -> str:
        resp = PROMPTS.title_prompt | llm | StrOutputParser()
        out = resp.invoke({"question": question})
        return out

title = TitleGenerator()
question = "give me a code that reads a pdf file and extract text in python"
output = title.make_chat_title(question)
print(output)
