from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

llm = ChatOpenAI(temperature=0)

def planner_agent():
    prompt = PromptTemplate(
        input_variables=["query"],
        template="Break the following problem into clear steps:\n{query}"
    )
    return LLMChain(llm=llm, prompt=prompt)

def research_agent():
    prompt = PromptTemplate(
        input_variables=["steps"],
        template="Provide detailed information for the following steps:\n{steps}"
    )
    return LLMChain(llm=llm, prompt=prompt)

def writer_agent():
    prompt = PromptTemplate(
        input_variables=["research"],
        template="Write a clear and structured explanation based on:\n{research}"
    )
    return LLMChain(llm=llm, prompt=prompt)

def reviewer_agent():
    prompt = PromptTemplate(
        input_variables=["draft"],
        template="Review and improve the following answer:\n{draft}"
    )
    return LLMChain(llm=llm, prompt=prompt)