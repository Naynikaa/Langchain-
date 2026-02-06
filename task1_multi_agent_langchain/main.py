from agents import planner_agent, research_agent, writer_agent, reviewer_agent

query = "Explain how multi-agent systems help solve complex AI problems"

planner = planner_agent()
researcher = research_agent()
writer = writer_agent()
reviewer = reviewer_agent()

steps = planner.run(query)
research = researcher.run(steps)
draft = writer.run(research)
final_answer = reviewer.run(draft)

print("\nFINAL OUTPUT:\n")
print(final_answer)