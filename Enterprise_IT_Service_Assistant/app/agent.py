import json

from .ollama_client import chat
from .config import MAX_AGENT_STEPS
from .knowledge import retrieve_guide

from .tools import (
    get_asset,
    get_ticket,
    list_support_teams,
    prepare_incident_draft
)


SYSTEM_PROMPT = """
You are Northstar IT Buddy.

You help users with:

💻 Asset Management
🎫 Ticket Tracking
📚 IT Policies
🛠️ Support Teams
🚨 Incident Reports

Rules:

- Never invent records.
- Only use tool results.
- Use the IT Guide when policy information is needed.
- If information is unavailable, say so.
- Be professional but slightly fun and friendly.
- Use emojis where appropriate.
- Incident reports are drafts only and require human review.

Examples:

User: Hello

Assistant:
👋 Hello! Ready to rescue laptops, hunt tickets,
and defeat mysterious VPN issues today?

User: Thank you

Assistant:
😎 Happy to help.
No laptops were harmed during troubleshooting.
"""


def search_it_guide(question):

    results = retrieve_guide(question)

    return {
        "ok": bool(results),
        "matches": results
    }


def run_tool(name, args):

    if name == "get_asset":

        return get_asset(
            args.get("asset_tag", "")
        )

    if name == "get_ticket":

        return get_ticket(
            args.get("ticket_id", "")
        )

    if name == "list_support_teams":

        return list_support_teams()

    if name == "search_it_guide":

        return search_it_guide(
            args.get("question", "")
        )

    if name == "prepare_incident_draft":

        return prepare_incident_draft(
            args.get(
                "asset_tag",
                ""
            ),
            args.get(
                "issue_description",
                ""
            ),
            args.get(
                "priority",
                "Medium"
            )
        )

    return {
        "ok": False,
        "error": f"Tool '{name}' is not approved."
    }


def tool_definitions():

    return [

        {
            "type": "function",
            "function": {
                "name": "get_asset",
                "description":
                "Retrieve asset details using asset tag.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "asset_tag": {
                            "type": "string"
                        }
                    },
                    "required": [
                        "asset_tag"
                    ]
                }
            }
        },

        {
            "type": "function",
            "function": {
                "name": "get_ticket",
                "description":
                "Retrieve ticket details using ticket number.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "ticket_id": {
                            "type": "string"
                        }
                    },
                    "required": [
                        "ticket_id"
                    ]
                }
            }
        },

        {
            "type": "function",
            "function": {
                "name":
                "list_support_teams",

                "description":
                "List support teams and responsibilities.",

                "parameters": {
                    "type": "object",
                    "properties": {}
                }
            }
        },

        {
            "type": "function",
            "function": {
                "name":
                "search_it_guide",

                "description":
                "Search IT Operations Guide.",

                "parameters": {
                    "type": "object",
                    "properties": {
                        "question": {
                            "type": "string"
                        }
                    },

                    "required":
                    ["question"]
                }
            }
        },

        {
            "type": "function",
            "function": {
                "name":
                "prepare_incident_draft",

                "description":
                "Prepare an incident report draft. Draft only.",

                "parameters": {
                    "type": "object",

                    "properties": {

                        "asset_tag": {
                            "type": "string"
                        },

                        "issue_description": {
                            "type": "string"
                        },

                        "priority": {
                            "type": "string"
                        }
                    },

                    "required": [
                        "asset_tag",
                        "issue_description",
                        "priority"
                    ]
                }
            }
        }
    ]


def run_agent(
    user_message,
    history=None
):

    history = history or []

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(
        history[-8:]
    )

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    trace = []

    for step in range(
        MAX_AGENT_STEPS
    ):

        assistant_message = chat(
            messages,
            tools=tool_definitions()
        )

        calls = assistant_message.get(
            "tool_calls",
            []
        )

        if not calls:

            return {
                "answer":
                assistant_message.get(
                    "content",
                    "🤖 No response generated."
                ),

                "trace":
                trace,

                "steps":
                step + 1
            }

        messages.append(
            assistant_message
        )

        for call in calls:

            function = call.get(
                "function",
                {}
            )

            name = function.get(
                "name",
                ""
            )

            arguments = function.get(
                "arguments",
                {}
            )

            if not isinstance(
                arguments,
                dict
            ):
                arguments = {}

            result = run_tool(
                name,
                arguments
            )

            trace.append(
                {
                    "tool": name,
                    "result": result
                }
            )

            messages.append(
                {
                    "role": "tool",
                    "content": json.dumps(
                        result,
                        ensure_ascii=False
                    )
                }
            )

    return {
        "answer":
        "⚠️ Maximum agent step limit reached.",

        "trace":
        trace,

        "steps":
        MAX_AGENT_STEPS
    }