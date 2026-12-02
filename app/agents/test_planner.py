from app.agents.planner import create_plan,executor

if __name__=='__main__':
    plan=create_plan(
        "Research langgraph and compare it with other agent frameworks"
    )

    print("\nGenerated Plan:\n")

    print(plan.model_dump_json(indent=2))

    print("\nExecuting Plan")
    result=executor(plan)
    print("\nFinal Execution State")
    print(result.model_dump_json(indent=2))

    