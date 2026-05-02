from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class ExampleState(TypedDict):
    query: str
    weather: str
    booking: str
    
def check_weather_node(state: ExampleState) :
    return {"weather": "sunny"}

def book_flight_node(state: ExampleState) :
    return {"booking": "flight booked"}
    
#build the graph
workflow = StateGraph(ExampleState)
workflow.add_node("check_weather", check_weather_node)
workflow.add_node("book_flight", book_flight_node)

#add the edges
workflow.add_edge(START, "check_weather")
workflow.add_edge("check_weather", "book_flight")
workflow.add_edge("book_flight", END)

#compile the graph
compiled_graph = workflow.compile()

#run the graph
response = compiled_graph.invoke({"query": "What's the weather in Bangalore?"})
print(response)