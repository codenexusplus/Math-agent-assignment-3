import re 
#Define math function
def add(a, b):
    return a + b
def multiply(a, b):
    return a * b
#Register functions as tools 
#tools ek dictionary hai or add and multiply keys hein register function sai tool dega when required
tools = {
    "add": add,
    "multiply": multiply
}
# Agent logic to parse and respond to math queries
#question.lower()
# Yeh function sawaal ke tamam alphabets ko chhote (lowercase) letters mein badal deta hai.
#example
# "What is 5 + 7?" 
# ban jata hai
# "what is 5 + 7?"
def math_agent(question):
    #clean & lower case the input
    question = question.lower().strip()
    #Addition pattern
    match = re.match(r"what is (\d+)\s*\+\s*(\d+)", question)
    if match:
        a, b = int(match.group(1)), int(match.group(2))
        result = tools["multiply"](a, b)
        return f"The answer is {result}."
#Test with atleast 3 characters
if __name__ == "__main__":
    test_questions = [
        "What is 3 +2?",
         "What is 8 *3?",
          "What is 9 +2?",
    ]
    for q in test_questions:
        print(f"Q: {q}")
        print(f"A: {math_agent(q)}")
