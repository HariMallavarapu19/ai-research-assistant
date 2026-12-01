from pydantic import Field,BaseModel
from app.core.llm import get_llm
from typing import Literal

class PlanStep(BaseModel):
    id:int 
    step_title:str
    description:str
    status:Literal['pending','failed','completed']='pending'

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


