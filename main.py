from agents.planner import plan_task
from agents.executor import execute_plan
from agents.verifier import verify_and_format


def main():
    print("=== AI Operations Assistant ===")

    user_task = input("Enter task: ")

    print("\n[Planner]")
    plan = plan_task(user_task)
    print(plan)

    print("\n[Executor]")
    results = execute_plan(plan)
    print(results)

    print("\n[Verifier]")
    final_output = verify_and_format(results)
    print(final_output)


if __name__ == "__main__":
    main()