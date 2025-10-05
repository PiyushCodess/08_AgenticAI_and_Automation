from crewai import Agent, Task, Crew

greeter=Agent(
    name="Greeter",
    role="welcome-agent",
    goal="greet the user and start the conversation",
    backstory="friendly assistant who starts every chat"
)

analyzer=Agent(
    name="Analyzer",
    role="understand questions",
    goal="Interpret the user query and identify the intent.",
    backstory="expert in naturall language understanding"
)

expert = Agent(
    name="expert",
    role="anwer provider",
    goal="give factual, clear responses to questions",
    backstory="specialized in AI, programming and general knowledge"
)

writer= Agent(
    name="writer",
    role="Engagement agent",
    goal="make responses more like human and fun",
    backstory="Creative storyteller with humor and wramth"
)

summarizer=Agent(
    name="summarizer",
    role="converation closer",
    goal="summarize conversation and provide closing remarks",
    backstory="concise communicator that wraps up chats"
)

task1 = Task(description="Greet User", agent=greeter)
task2 = Task(description="Analyze user's query", agent=analyzer)
task3 = Task(description="Provide factual response", agent=expert)
task4 = Task(description="make response engaging", agent=writer)
task5 = Task(description="Summarizes the conversation", agent=summarizer)

crew = Crew(
    agents=[greeter, analyzer, expert, writer, summarizer],
    tasks=[task1, task2, task3, task4, task5]
)

result = crew.kickoff()
print("Chatbot output: \n", result)