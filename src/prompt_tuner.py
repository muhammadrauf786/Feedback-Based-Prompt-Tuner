import argparse
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def get_llm_response(system_prompt: str, user_prompt: str, max_tokens: int = 250) -> str:
    if not openai:
        return "[Mocked Content: Install openai to see real output]"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "[Mocked Content: OPENAI_API_KEY not set]"

    openai.api_key = api_key
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            max_tokens=max_tokens
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"

def evaluate_output(goal: str, output: str) -> tuple:
    """Returns a tuple of (score, critique)."""
    sys_prompt = "You are an Evaluator. Grade the output out of 10 based on how well it achieves the Goal. Return your response in this exact format:\nSCORE: [number]\nCRITIQUE: [your critique]"
    user_prompt = f"Goal:\n{goal}\n\nOutput to Grade:\n{output}"
    
    eval_text = get_llm_response(sys_prompt, user_prompt, max_tokens=150)
    
    score = 0
    critique = eval_text
    
    for line in eval_text.split('\n'):
        if line.startswith("SCORE:"):
            try:
                score_str = line.replace("SCORE:", "").strip()
                score = int(score_str)
            except:
                score = 0
    
    return score, critique

def rewrite_prompt(goal: str, old_prompt: str, critique: str) -> str:
    sys_prompt = "You are an expert Prompt Engineer. You must rewrite the given System Prompt to be more specific and effective so that it avoids the flaws pointed out in the Critique. Return ONLY the new system prompt text."
    user_prompt = f"Target Goal: {goal}\nOld Prompt: {old_prompt}\nCritique: {critique}\n\nProvide the New Prompt:"
    return get_llm_response(sys_prompt, user_prompt, max_tokens=200)

def main():
    parser = argparse.ArgumentParser(description="Feedback Based Prompt Tuner")
    parser.add_argument("--goal", type=str, required=True, help="The target goal for the prompt output")
    args = parser.parse_args()

    MAX_ITERATIONS = 4
    TARGET_SCORE = 9
    
    current_prompt = "You are a helpful AI assistant. Fulfill the user's request."
    
    print(f"[*] Goal: {args.goal}")
    print(f"[*] Target Score: {TARGET_SCORE}/10\n")
    
    for i in range(1, MAX_ITERATIONS + 1):
        print(f"--- Iteration {i} ---")
        print(f"Current System Prompt: '{current_prompt}'")
        
        # 1. Generate
        output = get_llm_response(current_prompt, args.goal)
        print(f"\n[Generator Output]:\n{output}")
        
        # 2. Evaluate
        score, critique = evaluate_output(args.goal, output)
        print(f"\n[Evaluator Score]: {score}/10")
        print(f"[Evaluator Critique]: {critique}\n")
        
        # 3. Check Condition
        if score >= TARGET_SCORE:
            print("[+] Target score reached! Optimization successful.")
            break
            
        if i == MAX_ITERATIONS:
            print("[-] Max iterations reached without hitting target score.")
            break
            
        # 4. Optimize
        print("[*] Rewriting prompt based on critique...")
        current_prompt = rewrite_prompt(args.goal, current_prompt, critique)
        
    print("==================================================")
    print("               FINAL OPTIMIZED PROMPT")
    print("==================================================")
    print(current_prompt)

if __name__ == "__main__":
    main()
