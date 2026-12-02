from app.agents.planning_workflow import run_workflow

if __name__=="__main__":
    result=run_workflow(
        "Research LangGraph and prepare a report"
        "covering its architecture,features and benefits"
    )

    print("\n__FINAL RESULT___")
    print(result.model_dump_json(indent=2))

