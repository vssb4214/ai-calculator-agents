# AI Calculator Agents

A collection of AI-powered calculator agents that demonstrate different approaches to mathematical computation, including reversed logic and LLM integration.

## Features

- **Reversed Calculator**: Performs mathematical operations with reversed logic
- **AI Integration**: Uses Google Gemini and Ollama for intelligent analysis
- **LangChain Agents**: Demonstrates agent-based computation
- **Interactive Mode**: Command-line interface for testing
- **Comparison Tools**: Side-by-side normal vs reversed calculations

## Reversed Logic

The reversed calculator performs operations with inverted logic:

- **Addition (+) becomes Subtraction (-)**
- **Subtraction (-) becomes Addition (+)**
- **Multiplication (*) becomes Division (/)**
- **Division (/) becomes Multiplication (*)**

## Files

- `ai_calculator_agent.py`: Google Gemini-powered calculator with reversed logic
- `reversed_calculator.py`: LangChain agent with Ollama integration
- `requirements.txt`: Python dependencies
- `README.md`: This documentation

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API keys:**
   - For Google Gemini: Edit `ai_calculator_agent.py` and replace `YOUR_API_KEY_HERE` with your actual API key
   - For Ollama: Ensure Ollama is running with the `mistral` model

3. **Start Ollama (if using reversed_calculator.py):**
   ```bash
   ollama serve
   ollama pull mistral
   ```

## Usage

### AI Calculator Agent (Google Gemini)

```bash
python ai_calculator_agent.py
```

This agent:
- Uses Google Gemini for intelligent problem analysis
- Performs reversed calculations
- Provides detailed explanations
- Includes interactive mode

### Reversed Calculator (Ollama + LangChain)

```bash
python reversed_calculator.py
```

This agent:
- Uses Ollama with LangChain for agent-based computation
- Compares normal vs reversed calculations
- Provides LLM-powered explanations
- Includes comprehensive testing

## Example Output

```
Expression: 5 + 3
Normal result: 8
Reversed result: 2
LLM Analysis: The normal calculation adds 5 and 3 to get 8, while the reversed calculation subtracts 3 from 5 to get 2.
```

## Interactive Mode

Both calculators include interactive modes where you can:

1. Enter mathematical expressions
2. See normal vs reversed results
3. Get AI-powered explanations
4. Compare different approaches

## Supported Operations

- **Addition**: `+`
- **Subtraction**: `-`
- **Multiplication**: `*`
- **Division**: `/`

## Error Handling

The calculators handle:
- Invalid expressions
- Division by zero
- Malformed input
- API failures (with fallback to basic calculation)

## Configuration

### Environment Variables

```bash
# Ollama configuration
export OLLAMA_MODEL="mistral"
export OLLAMA_BASE_URL="http://localhost:11434"

# Google Gemini (set in code)
GEMINI_API_KEY="your-api-key-here"
```

### Model Selection

- **Google Gemini**: Fast, cloud-based AI model
- **Ollama Mistral**: Local, privacy-focused AI model

## Development

### Adding New Operations

1. Add the operation to the `reversed_ops` dictionary
2. Implement the reversed logic
3. Update the regex pattern for parsing
4. Add test cases

### Customizing Prompts

Modify the AI prompts in both files to:
- Change the analysis style
- Add domain-specific knowledge
- Improve explanation quality
- Handle edge cases

## Testing

Both calculators include built-in test cases:

- Basic arithmetic operations
- Edge cases (division by zero)
- Complex expressions
- Error handling

## Use Cases

- **Educational**: Understanding mathematical concepts
- **AI Research**: Exploring agent-based computation
- **Logic Testing**: Verifying reversed operations
- **Interactive Learning**: Hands-on mathematical exploration

## License

This is a demo application for educational purposes.
