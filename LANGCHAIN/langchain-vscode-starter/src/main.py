import os, sys
from dotenv import load_dotenv
from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def run(prompt_text: str):
    load_dotenv()
    llm = OpenAI(temperature=0.3)
    prompt = PromptTemplate.from_template("{text}")
    chain = LLMChain(llm=llm, prompt=prompt)
    print(chain.run(prompt_text))

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "Say hello from a LangChain script."
    run(text)
