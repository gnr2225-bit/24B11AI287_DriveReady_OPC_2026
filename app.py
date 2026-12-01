
import uuid

from langgraph.types import Command
from graph import graph


while True:
    message = input("\nCustomer (or type 'quit'): ").strip()

    if message.lower() == "quit":
        print("Thank you!")
        break

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        result = graph.invoke(
            {"message": message},
            config
        )

        # Check whether owner approval is required
        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]

            print("\nOWNER APPROVAL REQUIRED")
            print("Order details:", order)

            answer = input("Approve this order? (yes/no): ")

            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBakery Bot:", result["reply"])

    except Exception as error:
        print("\nSorry, I couldn't process that order.")
        print("Error:", error)
