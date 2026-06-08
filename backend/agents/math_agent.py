from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from config.settings import Settings
from tools.math_tool import math_solver
from prompts.system_prompt import SYSTEM_PROMPT
from prompts.response_prompt import RESPONSE_PROMPT


class MathAgent:

    def __init__(self):

        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=Settings.GROQ_API_KEY,
            temperature=0
        )

        self.llm_with_tools = self.llm.bind_tools(
            [math_solver]
        )

    def solve(self, query: str):

        # ----------------------------
        # First LLM Call
        # Decide whether to use tool
        # ----------------------------
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=query)
        ]

        try:
           response = self.llm_with_tools.invoke(messages)

        except Exception:
            return (
                "I couldn't process that calculation. "
                "The expression may be invalid or unsupported."
            )

        # If model directly answers
        if not response.tool_calls:
            return response.content

        # ----------------------------
        # Execute Tool
        # ----------------------------
        tool_call = response.tool_calls[0]

        tool_args = tool_call["args"]

        tool_result = math_solver.invoke(tool_args)

        # ----------------------------
        # Second LLM Call
        # Generate Human-Friendly Answer
        # ----------------------------
        final_messages = [
            SystemMessage(content=RESPONSE_PROMPT),

            HumanMessage(
                content=f"""
                    User Query:
                        {query}

                    Tool Result:
                        {tool_result}
                """
            )
        ]

        final_response = self.llm.invoke(
            final_messages
        )

        return final_response.content