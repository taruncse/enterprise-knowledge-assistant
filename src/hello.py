from dotenv import load_dotenv
import anthropic

load_dotenv()                      # reads the key from .env
client = anthropic.Anthropic()     # picks up ANTHROPIC_API_KEY automatically
msg = client.messages.create(
    model="claude-haiku-5-5",      # cheapest model, fine for testing
    max_tokens=100,
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(msg.content[0].text)