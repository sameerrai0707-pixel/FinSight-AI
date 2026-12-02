from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from backend.ai.financial_analyst.llm import get_llm

from backend.ai.financial_analyst.tools import financial_tools

from backend.ai.financial_analyst.prompts import SYSTEM_PROMPT


class FinancialAnalyst:

    def __init__(self):

        self.llm = get_llm().bind_tools(financial_tools)

        self.tools = {
            tool.name: tool
            for tool in financial_tools
        }

    def ask(self, question):

        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=question + " /no_think")
        ]

        max_iterations = 5

        for _ in range(max_iterations):

            response = self.llm.invoke(messages)

            messages.append(response)

            # Check whether Qwen requested any tools
            if not response.tool_calls:

                return response.content

            # Execute requested tools
            for tool_call in response.tool_calls:

                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                tool_id = tool_call["id"]

                if tool_name not in self.tools:

                    result = "Error: Unknown financial tool."

                else:

                    try:
                        result = self.tools[tool_name].invoke(
                            tool_args
                        )

                    except Exception as error:
                        result = f"Tool execution failed: {error}"

                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_id
                    )
                )

        return (
            "I could not complete the analysis within "
            "the allowed number of tool calls."
        )


# --------------------------------------------------
# TEST THE FINANCIAL ANALYST
# --------------------------------------------------

if __name__ == "__main__":

    analyst = FinancialAnalyst()

    print("\n================================")
    print("       FINSIGHT AI ANALYST")
    print("================================")

    while True:

        question = input("\nAsk a financial question: ")

        if question.lower() in ["exit", "quit", "bye"]:
            print("\nExiting FinSight AI...")
            break

        try:

            answer = analyst.ask(question)

            print("\nFinSight AI Response:\n")
            print(answer)

        except Exception as error:

            print("\nError:", error)