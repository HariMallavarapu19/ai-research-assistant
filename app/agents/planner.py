from pydantic import Field,BaseModel
from app.core.llm import get_llm
from typing import Literal

class PlanStep(BaseModel):
    id:int 
    step_title:str
    description:str
    status:Literal['pending','failed','completed']='pending'
    result:str | None=None
class AgentPlan(BaseModel):
    task:str
    steps:list[PlanStep]=Field(min_length=1)

def create_plan(task:str)->AgentPlan: 
    llm=get_llm().with_structured_output(AgentPlan)
    plan=llm.invoke(
        f"""
Create a practical plan step by step plan for this task:
{task}
Requirements:
-Create between 3-6 steps.
-Make each step specicic and actionable
-step must be ordered logically
- Initially set every step status to pending
"""
    )

    return plan   


def executor(plan:AgentPlan)->AgentPlan:

    for step in plan.steps:
        try:
            ##Stimulate the execution 
            #We integrate actual tools in a later practical.
            step.result=f"Successfully executed:{step.description}"
            step.status="completed"
        except Exception as error:
            step.status="failed"
            step.resul=str(error)
            break

    return plan







