from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition
)

from backend.ai.financial_analyst.llm import get_llm

from backend.ai.financial_analyst.tools import financial_tools

from backend.ai.financial_analyst.prompts import SYSTEM_PROMPT

from langgraph.checkpoint.memory import InMemorySaver


# ============================================================
# FINSIGHT AI - LANGGRAPH AGENT
# ============================================================

class FinancialAgent:

    def __init__(self):

        # Initialize local Qwen model
        self.llm = get_llm().bind_tools(financial_tools)

        # Create graph
        builder = StateGraph(MessagesState)

        # ----------------------------------------------------
        # AI ASSISTANT NODE
        # ----------------------------------------------------

        def assistant(state: MessagesState):

            messages = [
                SystemMessage(content=SYSTEM_PROMPT)
            ] + state["messages"]

            response = self.llm.invoke(messages)

            return {
                "messages": [response]
            }

        # ----------------------------------------------------
        # ADD NODES
        # ----------------------------------------------------

        builder.add_node(
            "assistant",
            assistant
        )

        builder.add_node(
            "tools",
            ToolNode(financial_tools)
        )

        # ----------------------------------------------------
        # ADD EDGES
        # ----------------------------------------------------

        builder.add_edge(
            START,
            "assistant"
        )

        builder.add_conditional_edges(
            "assistant",
            tools_condition
        )

        builder.add_edge(
            "tools",
            "assistant"
        )

        # Compile graph
        # Initialize conversation memory
        self.memory = InMemorySaver()

        # Compile graph with memory
        self.graph = builder.compile(
            checkpointer=self.memory
        )


    # ========================================================
    # ASK QUESTION
    # ========================================================

    def ask(self, question: str, session_id: str):

        result = self.graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config={
            "configurable": {
                "thread_id": session_id
            },
            "recursion_limit": 15
        }
    )

        return result["messages"][-1].content


# ============================================================
# TEST LANGGRAPH AGENT
# ============================================================

if __name__ == "__main__":

    agent = FinancialAgent()

    print("\n================================")
    print("     FINSIGHT AI LANGGRAPH")
    print("================================")

    while True:

        question = input("\nAsk a financial question: ")

        if question.lower() in ["exit", "quit", "bye"]:

            print("\nExiting FinSight AI...")
            break

        try:

            answer = agent.ask(question, session_id="finsight_user")

            print("\nFinSight AI Response:\n")
            print(answer)

        except Exception as error:

            print("\nError:", error)