from agno.agent import Agent
from agno.memory import Memory

planner = Agent(name="Planner", memory=Memory())
executor = Agent(name="Executor", memory=Memory())

plan = planner.act("Plan a one-day trip to Goa")
print("Plan:", plan)

execution = executor.act(f"Execute: {plan}")
print("Execution:", execution)
