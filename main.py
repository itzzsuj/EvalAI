from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Initialize Llama3
llm = OllamaLLM(model="llama3")

# Load prompt template
with open("prompts/project_generator.txt", "r") as f:
    template = f.read()

prompt = PromptTemplate(
    input_variables=["syllabus"],
    template=template,
)

# New recommended way: use chain as a RunnableSequence
chain = prompt | llm  # Pipe the prompt into the LLM

# Run example
if __name__ == "__main__":
    syllabus_text = "Unit 1: Advanced Data Structures & Algorithms – Arrays and Strings, Linked Lists, Stacks and Queues, Trees, Graphs, Hashing, Heaps and Priority Queues, Sorting Algorithms, Searching Algorithms, Dynamic Programming, Greedy Algorithms, Divide and Conquer, Backtracking, Complexity Analysis"
    response = chain.invoke({"syllabus": syllabus_text})
    print("\n📘 Generated Project Statements:\n")
    print(response)
