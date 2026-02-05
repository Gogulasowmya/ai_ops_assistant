from llm.llm_client import call_llm


def verify_and_format(results):
    system_prompt = "Verifier Agent"
    return call_llm(system_prompt, str(results))
