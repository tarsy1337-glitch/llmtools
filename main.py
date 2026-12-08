import os
import json

import requests
from dotenv import load_dotenv

import tools
from utils import ask_llm


load_dotenv()

messages = []

def main():
    while True:
        inp = input(" > ")
        if not inp or inp == "q":
            break

        messages.append(
            {
                "content": inp,
                "role": "user"
            }
        )
    
        for _ in range(100):
            answer, tool_calls = ask_llm(messages)

            messages.append(
                {
                    "content": answer,
                    "role": "assistant",
                    # "tool_calls": tool_calls or [],
                }
            )

            if answer:
                print("->", answer)

            if not tool_calls:
                break

            for call in tool_calls:
                func_name = call["function"]["name"]
                print(f"Разрешить вызов {func_name}?")
                inp = input("y/n? ")
                if inp != "y":
                    messages.append(
                        {
                            "role": "tool",
                            "content": "ВЫЗОВ ЗАПРЕЩЕН",
                            "tool_call_id": call["id"]
                        }
                    )   
                else:
                    func = tools.tools_runner.get(func_name)
                    result = func(
                        **json.loads(call["function"]["arguments"])
                    )
                    messages.append(
                        {
                            "role": "tool",
                            "content": json.dumps(result),
                            "tool_call_id": call["id"]
                        }
                    )
       
    print("Агент завершен")


if __name__ == "__main__":
    main()