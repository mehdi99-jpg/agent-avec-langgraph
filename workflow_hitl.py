import time
import uuid
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.func import entrypoint, task
from langgraph.types import interrupt, Command

@task
def write_essay(topic: str) -> str:
    time.sleep(1)
    return f"Essay draft about {topic}"

@entrypoint(checkpointer=InMemorySaver())
def workflow(topic: str) -> dict:
    draft = write_essay(topic).result()
    approved = interrupt({"draft": draft, "action": "approve or reject"})
    return {"draft": draft, "approved": approved}

if __name__ == "__main__":
    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    # Première excécution
    print("--- First execution ---")
    for item in workflow.stream("cats", config):
        print(item)

    # Deuxième excécution
    print("\n--- Second execution (resume) ---")
    for item in workflow.stream(Command(resume=True), config):
        print(item)
