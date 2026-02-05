from tools.github_tool import search_github_repo
from tools.weather_tool import get_weather


def execute_plan(plan):
    results = []

    for step in plan["steps"]:
        if step["tool"] == "github":
            results.append({
                "github": search_github_repo(step["input"])
            })

        elif step["tool"] == "weather":
            results.append({
                "weather": get_weather(step["input"])
            })

    return results
