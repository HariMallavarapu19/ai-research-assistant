
from pydantic import Field, BaseModel
from app.core.llm import get_llm
from typing import Literal


# 1. STRUCTURED PLAN

class PlanStep(BaseModel):
    id: int
    step_title: str
    description: str
    status: Literal["pending", "failed", "completed"] = "pending"
    result: str | None = None


class AgentPlan(BaseModel):
    task: str
    steps: list[PlanStep] = Field(min_length=1)


# 2. PLAN GENERATION

def create_plan(task: str) -> AgentPlan:

    llm = get_llm().with_structured_output(AgentPlan)

    plan = llm.invoke(
        f"""
        Create a practical step-by-step plan for this task:

        {task}

        Requirements:
        - Create between 3 and 6 steps.
        - Make each step specific and actionable.
        - Steps must be ordered logically.
        - Initially set every step status to pending.
        """
    )

    return plan


# 3. PLAN EXECUTION

def executor(plan: AgentPlan) -> AgentPlan:

    for step in plan.steps:

        try:
            print(f"\nExecuting: {step.step_title}")

            # Simulated execution
            # Actual tools will be integrated later.

            step.result = f"Successfully executed: {step.description}"
            step.status = "completed"

        except Exception as error:

            step.status = "failed"
            step.result = str(error)

            break

    return plan


# 4. REFLECTION AND CRITIQUE

def evaluate(plan: AgentPlan) -> str:

    llm = get_llm()

    results = plan.model_dump_json(indent=2)

    response = llm.invoke(
        f"""
        You are an evaluator.

        Evaluate these execution results:

        {results}

        Check:
        1. Are all steps completed?
        2. Does every step have a result?
        3. Are there any failed steps?

        Return exactly one decision:

        PASS: If all steps are completed and have results.

        FAIL: If any step failed or is incomplete.

        Explain your decision briefly.
        """
    )

    return response.content


# 5. COMPLETE WORKFLOW

def run_workflow(task: str, max_attempts: int = 2):

    print("\n--- PLAN GENERATION ---")

    plan = create_plan(task)

    print(plan.model_dump_json(indent=2))

    for attempt in range(1, max_attempts + 1):

        print(f"\n--- EXECUTION ATTEMPT {attempt} ---")

        plan = executor(plan)

        print("\n--- REFLECTION AND CRITIQUE ---")

        evaluation = evaluate(plan)

        print(evaluation)

        if evaluation.strip().upper().startswith("PASS"):

            print("\nWorkflow completed successfully!")

            return plan

        print("\nProblems detected. Improvement required.")

        for step in plan.steps:

            if step.status != "completed" or not step.result:

                step.status = "pending"
                step.result = None

    print("\nMaximum attempts reached.")

    return plan
