def human_approval(state):

    if not state["requires_approval"]:

        state["approval_status"] = "Approved"

        return state

    print()

    print("=" * 50)

    print("HUMAN APPROVAL REQUIRED")

    print("=" * 50)

    print()

    print(state["query"])

    print()

    decision = input(

        "Approve? (yes/no): "

    )

    if decision.lower() == "yes":

        state["approval_status"] = "Approved"

    else:

        state["approval_status"] = "Rejected"

        state["response"] = (

            "Your request has been rejected by the supervisor."

        )

    return state