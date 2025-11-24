import json
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from app.engine import get_llm
from app.tools import search_web, scrape_website, save_file

SYSTEM_PROMPT = """
You are an AI Researcher. You MUST output strict JSON.

TOOLS:
1. search_web(query): Search internet. Input: string.
2. scrape_website(url): Read URL. Input: Valid HTTP URL string.
3. save_file(content): Save the final report. Input: The text content to save.

FORMAT:
{
  "thought": "Reasoning here...",
  "action": "tool_name", 
  "action_input": "input_content"
}

When you have the answer, use 'save_file' to write the result.
"""

def run_agent(query: str):
    llm = get_llm()
    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=query)]
    
    print(f"🤖 AGENT STARTED: {query}")

    for step in range(10):
        print(f"\n🔄 STEP {step + 1}...")
        
        try:
            response = llm.invoke(messages)
            ai_content = response.content
            
            # Clean JSON (Llama 3 often adds markdown)
            clean_content = ai_content.replace("```json", "").replace("```", "").strip()
            decision = json.loads(clean_content)
            
            action = decision.get("action")
            action_input = decision.get("action_input")
            thought = decision.get("thought")
            
            print(f"   🧠 THOUGHT: {thought}")
            print(f"   ⚡ REQUESTED: {action} -> {str(action_input)[:50]}...")

            observation = ""
            
            # --- TOOL LOGIC ---
            if action == "search_web":
                observation = search_web(action_input)
                
            elif action == "scrape_website":
                # GUARDRAIL: Check if it's actually a URL
                if str(action_input).startswith("http"):
                    observation = scrape_website(action_input)
                else:
                    observation = "Error: You must provide a valid HTTP URL, not a website name."

            elif action == "save_file":
                # GUARDRAIL: We force the filename to be 'final_report.txt' 
                # to stop the model from messing up the arguments.
                observation = save_file("final_report.txt", str(action_input))
                print(f"   🏁 COMPLETE: {observation}")
                return f"Mission Complete. File saved: {observation}"

            else:
                observation = "Error: Unknown tool."

            # Feed result back to brain
            messages.append(AIMessage(content=clean_content))
            messages.append(HumanMessage(content=f"OBSERVATION: {observation}"))
            
        except json.JSONDecodeError:
            print(f"   ❌ JSON ERROR: Retrying...")
        except Exception as e:
            print(f"   ❌ ERROR: {str(e)}")
            
    return "Agent timed out."