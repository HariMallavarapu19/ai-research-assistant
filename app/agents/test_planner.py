from app.agents.planner import create_plan

if __name__=='__main__':
    plan=create_plan(
        "Research langgraph and compare it with other agent frameworks"
    )

    print("\nGenerated Plan:\n")

    print(plan.model_dump_json(indent=2))