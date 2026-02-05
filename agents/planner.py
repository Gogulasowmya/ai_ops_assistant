import json
from llm.llm_client import call_llm


def plan_task(user_task):
    system_prompt = "Planner Agent"
    response = call_llm(system_prompt, user_task)

    return json.loads(response)