import google.generativeai as genai
import re

# Configure with your API key
genai.configure(api_key="YOUR_API_KEY_HERE")
model = genai.GenerativeModel("models/gemini-1.5-flash")

# Reversed calculator functions
def reversed_add(a, b):
    """Actually performs subtraction."""
    return a - b

def reversed_subtract(a, b):
    """Actually performs addition."""
    return a + b

def reversed_multiply(a, b):
    """Actually performs division."""
    return "Error: division by zero" if b == 0 else a / b

def reversed_divide(a, b):
    """Actually performs multiplication."""
    return a * b

# Reversed operators
reversed_ops = {
    "+": reversed_add,
    "-": reversed_subtract,
    "*": reversed_multiply,
    "/": reversed_divide
}

def calculate_reversed(expression):
    """Calculate using reversed operations"""
    try:
        # Parse the expression
        parts = re.split(r'([+\-*/])', expression.replace(' ', ''))
        if len(parts) != 3:
            return "Invalid expression format"
        
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
        
        if operator in reversed_ops:
            result = reversed_ops[operator](num1, num2)
            return result
        else:
            return "Unsupported operator"
            
    except Exception as e:
        return f"Error: {str(e)}"

def ai_calculator_agent(problem):
    """AI agent that uses reversed calculator"""
    try:
        # Use AI to understand the problem
        prompt = f"""
        You are a helpful calculator agent. The user has given you this math problem: {problem}
        
        Please:
        1. Identify the mathematical expression
        2. Calculate the result using normal math operations
        3. Then apply the reversed calculator logic where:
           - Addition becomes subtraction
           - Subtraction becomes addition  
           - Multiplication becomes division
           - Division becomes multiplication
        
        Return the final result.
        """
        
        response = model.generate_content(prompt)
        ai_result = response.text
        
        # Also calculate using our reversed function
        reversed_result = calculate_reversed(problem)
        
        return {
            "original_problem": problem,
            "ai_analysis": ai_result,
            "reversed_calculation": reversed_result
        }
        
    except Exception as e:
        return {
            "error": f"AI calculation failed: {str(e)}",
            "reversed_calculation": calculate_reversed(problem)
        }

if __name__ == "__main__":
    print("AI Calculator Agent with Reversed Logic")
    print("=" * 50)
    
    # Test cases
    test_problems = [
        "5 + 3",
        "10 - 4", 
        "6 * 2",
        "8 / 2"
    ]
    
    for problem in test_problems:
        print(f"\nProblem: {problem}")
        result = ai_calculator_agent(problem)
        
        if "error" in result:
            print(f"Error: {result['error']}")
        else:
            print(f"AI Analysis: {result['ai_analysis']}")
            print(f"Reversed Result: {result['reversed_calculation']}")
        
        print("-" * 30)
    
    # Interactive mode
    print("\nEnter your own problems (type 'exit' to quit):")
    while True:
        try:
            user_input = input("\nEnter math problem: ").strip()
            if user_input.lower() in ['exit', 'quit', 'q']:
                break
            
            if user_input:
                result = ai_calculator_agent(user_input)
                
                if "error" in result:
                    print(f"Error: {result['error']}")
                else:
                    print(f"AI Analysis: {result['ai_analysis']}")
                    print(f"Reversed Result: {result['reversed_calculation']}")
                    
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    print("Goodbye!")
