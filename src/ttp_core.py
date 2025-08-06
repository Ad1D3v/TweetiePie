import os
import getpass
from typing import List, Sequence
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langgraph.graph import END, MessageGraph

# Handle Environment Variables
if "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter your Google API key: ")
if "LANGSMITH_API_KEY" not in os.environ:
    os.environ["LANGSMITH_API_KEY"] = getpass.getpass("Enter your Langsmith API key: ")
if "MODEL_NAME" not in os.environ:
    os.environ["MODEL_NAME"] = getpass.getpass("Enter your Model Name: ")

# Create the Generator Model
gen_llm = ChatGoogleGenerativeAI(
    model = os.environ.get("MODEL_NAME"),
    temperature=0.6,
    max_retries=2
)

# Create a Prompt Template for Generator Model
gen_prompt = ChatPromptTemplate.from_messages(
    [
        (
            'system',
            '''You are a Twitter expert assigned to craft outstanding tweets.
            Generate only one tweet which is the most engaging and impactful tweet possible based on the user's request.
            If the user provides feedback, refine and enhance your previous attempts accordingly for maximum engagement.
            If the user feedback remarks that the tweet is good, then only send the final tweet as result, strip off all irrelevant text and add a prefix of 'GENERATED_TWEET:'.''',
        ),
        MessagesPlaceholder(variable_name='messages'),
    ]
)

# Utilize LCEL to Create the Generator Chain Object
gen_chain  = gen_prompt | gen_llm

# Create the Critic Model
crit_llm = ChatGoogleGenerativeAI(
    model = os.environ.get("MODEL_NAME"),
    temperature=0,
    max_retries=2
)

# Create a Prompt Template for Critic Model
crit_prompt = ChatPromptTemplate.from_messages(
    [
        (
            'system',
            '''You are a Twitter influencer known for your engaging content and sharp insights.
            Review and critique the user’s tweet.
            Provide constructive feedback, focusing on enhancing its depth, style, and overall impact.
            Offer specific suggestions to make the tweet more compelling and engaging for their audience.'''
        ),
        MessagesPlaceholder(variable_name='messages'),
    ]
)

# Utilize LCEL to Create the Critic Chain Object
crit_chain  = crit_prompt | crit_llm

#########Graph Stuff###########

### Define the Graph
# Define the Generator Node
def generator_node(state: Sequence[BaseMessage]):
    return gen_chain.invoke({'messages': state})

# Define the Critic Node
def critic_node(messages: Sequence[BaseMessage]) -> List[BaseMessage]:
    # Map Messages we need to adjust
    cls_map = {'ai': HumanMessage, 'human': AIMessage}
    translated = [messages[0]] + [cls_map[msg.type](content=msg.content) for msg in messages[1:]]
    res = crit_chain.invoke({'messages': translated})
    return HumanMessage(content=res.content)

# Define Function for Conditional Edge
MAX_ITERATIONS = 5
def should_continue(state: List[BaseMessage]):
    if len(state) > MAX_ITERATIONS:
        return END
    return 'critic'

### Build the Graph
# Initialize the Graph
builder = MessageGraph()

# Add the Nodes
builder.add_node('generator', generator_node)
builder.add_node('critic', critic_node)

# Set the Startpoint
builder.set_entry_point('generator')

# Add the Edges
builder.add_conditional_edges('generator', should_continue)
builder.add_edge('critic', 'generator')

# Compile the Graph
graph = builder.compile()

# Format Results
def generate_result(gen_task: str):
    inputs = HumanMessage(content = gen_task)
    response = graph.invoke(inputs)
    res_key = "GENERATED_TWEET:"
    for res in response:
        if res_key in (res.content):
            result = str(res.content)
    idx = result.find(res_key)
    if idx != -1:
        final_response = result[idx + len(res_key):]
    return final_response