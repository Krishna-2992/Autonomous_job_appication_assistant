from agent.controller import AgentController

def main():
    goal = "AI Engineer"

    agent = AgentController(goal=goal, location="india", limit=3)
    result = agent.run()

    print("\n=== FINAL OUTPUT ===")
    print(result)


if __name__ == "__main__":
    main()
