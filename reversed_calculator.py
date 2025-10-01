import warnings
import re
import os
from langchain.agents import initialize_agent, Tool, AgentType
from langchain_ollama import OllamaLLM

# Remove warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

# Reverse logic
def reversed_calc(expr: str) -> str:
    expr = expr.strip().replace('"', '').replace("'", '')
    m = re.fullmatch(r"(-?\d+(?:\.\d+)?|\d+/\d+)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?|\d+/\d+)", expr)
    if not m:
        return "Error: could not parse expression."
    left, op, right = m.groups()
    to_num = lambda s: float(s) if "/" not in s else float(s.split("/")[0]) / float(s.split("/")[1])
    a, b = to_num(left), to_num(right)

    # Reversed operations
    if op == "+":
        res = a - b
    elif op == "-":
        res = a + b
    elif op == "*":
        res = a / b if b else "Error: division by zero"
    elif op == "/":
        res = a * b
    else:
        return "Unsupported operation."

    return str(int(res) if isinstance(res, float) and res.is_integer() else res)

def normal_calc(expr: str) -> str:
    """Normal calculator for comparison"""
    expr = expr.strip().replace('"', '').replace("'", '')
    m = re.fullmatch(r"(-?\d+(?:\.\d+)?|\d+/\d+)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?|\d+/\d+)", expr)
    if not m:
        return "Error: could not parse expression."
    left, op, right = m.groups()
    to_num = lambda s: float(s) if "/" not in s else float(s.split("/")[0]) / float(s.split("/")[1])
    a, b = to_num(left), to_num(right)

    # Normal operations
    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        res = a / b if b else "Error: division by zero"
    else:
        return "Unsupported operation."

    return str(int(res) if isinstance(res, float) and res.is_integer() else res)

def main():
    print("Reversed Calculator Agent")
    print("=" * 40)
    print("This calculator performs REVERSED operations:")
    print("  + becomes - (subtraction)")
    print("  - becomes + (addition)")
    print("  * becomes / (division)")
    print("  / becomes * (multiplication)")
    print("=" * 40)
    
    # Initialize LLM
    try:
        llm = OllamaLLM(model="mistral")
        
        # Create tools
        tools = [
            Tool(
                name="reversed_calculator",
                description="Calculate expressions using reversed operations (+, -, *, / become -, +, /, *)",
                func=reversed_calc
            ),
            Tool(
                name="normal_calculator", 
                description="Calculate expressions using normal operations",
                func=normal_calc
            )
        ]
        
        # Initialize agent
        agent = initialize_agent(
            tools=tools,
            llm=llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True
        )
        
        print("LLM Agent initialized successfully!")
        
    except Exception as e:
        print(f"Failed to initialize LLM agent: {e}")
        print("Running in basic mode...")
        agent = None
    
    # Test cases
    test_expressions = [
        "5 + 3",
        "10 - 4",
        "6 * 2", 
        "8 / 2",
        "12 + 7",
        "20 - 8"
    ]
    
    print("\nRunning test cases:")
    print("-" * 40)
    
    for expr in test_expressions:
        print(f"\nExpression: {expr}")
        
        # Normal calculation
        normal_result = normal_calc(expr)
        print(f"Normal result: {normal_result}")
        
        # Reversed calculation
        reversed_result = reversed_calc(expr)
        print(f"Reversed result: {reversed_result}")
        
        # LLM analysis if available
        if agent:
            try:
                llm_response = agent.run(f"Compare normal and reversed calculation for {expr}. Normal: {normal_result}, Reversed: {reversed_result}")
                print(f"LLM Analysis: {llm_response}")
            except Exception as e:
                print(f"LLM analysis failed: {e}")
        
        print("-" * 20)
    
    # Interactive mode
    print("\nInteractive mode (type 'exit' to quit):")
    while True:
        try:
            user_input = input("\nEnter expression: ").strip()
            if user_input.lower() in ['exit', 'quit', 'q']:
                break
            
            if user_input:
                print(f"\nExpression: {user_input}")
                
                # Normal calculation
                normal_result = normal_calc(user_input)
                print(f"Normal result: {normal_result}")
                
                # Reversed calculation
                reversed_result = reversed_calc(user_input)
                print(f"Reversed result: {reversed_result}")
                
                # LLM analysis if available
                if agent:
                    try:
                        llm_response = agent.run(f"Explain the difference between normal and reversed calculation for {user_input}")
                        print(f"LLM Explanation: {llm_response}")
                    except Exception as e:
                        print(f"LLM analysis failed: {e}")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    print("Goodbye!")

if __name__ == "__main__":
    main()
