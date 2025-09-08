from traders import Trader
from typing import List
import asyncio
from tracers import LogTracer
from agents import add_trace_processor, OpenAIChatCompletionsModel
from market import is_market_open
from dotenv import load_dotenv
from openai import AsyncOpenAI
import os

load_dotenv(override=True)

RUN_EVERY_N_MINUTES = int(os.getenv("RUN_EVERY_N_MINUTES", "60"))
RUN_EVEN_WHEN_MARKET_IS_CLOSED = (
    os.getenv("RUN_EVEN_WHEN_MARKET_IS_CLOSED", "false").strip().lower() == "true"
)
USE_MANY_MODELS = os.getenv("USE_MANY_MODELS", "false").strip().lower() == "true"

# Trader configurations
names = ["Warren", "George", "Ray", "Cathie"]
lastnames = ["Patience", "Bold", "Systematic", "Innovation"]

# OpenRouter configuration
openai_api_key = os.getenv('OPENAI_API_KEY')
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

if USE_MANY_MODELS:
    # Best free models with full tool support
    model_names = [
        "google/gemini-flash-1.5",              # Best overall free model
        "deepseek/deepseek-chat",               # Strong reasoning
        "mistralai/mistral-7b-instruct:free",   # Systematic approach
        "meta-llama/llama-3.2-3b-instruct:free" # Innovation focused
    ]
    short_model_names = ["Gemini Flash 1.5", "DeepSeek Chat", "Mistral 7B Free", "Llama 3.2 3B Free"]
else:
    # Single best free model for all traders
    model_names = ["google/gemini-flash-1.5"] * 4
    short_model_names = ["Gemini Flash 1.5"] * 4


def validate_openrouter_key(api_key: str) -> bool:
    """Validate that the API key looks like a valid OpenRouter key"""
    if not api_key:
        return False
    return api_key.startswith('sk-or-v1-') and len(api_key) > 20


async def test_model_connection(model: OpenAIChatCompletionsModel, model_name: str) -> bool:
    """Test if a model connection works"""
    try:
        # Try a simple completion to test the connection
        response = await model.openai_client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        return True
    except Exception as e:
        print(f"❌ Model {model_name} failed connection test: {e}")
        return False


def create_model_objects() -> List[OpenAIChatCompletionsModel]:
    """Create actual model objects for OpenRouter with validation"""
    if not validate_openrouter_key(openai_api_key):
        raise ValueError(
            "Invalid OpenRouter API key. Make sure your OPENAI_API_KEY starts with 'sk-or-v1-' "
            "and is from https://openrouter.ai/keys"
        )
    
    models = []
    
    for model_name in model_names:
        try:
            openai_client = AsyncOpenAI(
                base_url=OPENROUTER_BASE_URL,
                api_key=openai_api_key,
                # Add additional headers for OpenRouter
                default_headers={
                    "HTTP-Referer": "https://github.com/your-repo",  # Replace with your actual repo
                    "X-Title": "AI Trading Bot"
                }
            )
            
            model = OpenAIChatCompletionsModel(
                model=model_name,
                openai_client=openai_client
            )
            models.append(model)
            
        except Exception as e:
            print(f"❌ Failed to create model {model_name}: {e}")
            # Fallback to a working model if one fails
            continue
    
    if not models:
        raise RuntimeError("No models could be created successfully")
    
    return models


def create_traders() -> List[Trader]:
    """Create traders with proper model objects"""
    traders = []
    models = create_model_objects()
    
    # If we have fewer models than traders (due to failures), reuse working models
    if len(models) < len(names):
        print(f"⚠️  Only {len(models)} models available, will reuse for {len(names)} traders")
        while len(models) < len(names):
            models.extend(models[:len(names) - len(models)])
    
    for name, lastname, model, short_name in zip(names, lastnames, models, short_model_names):
        try:
            trader = Trader(name, lastname, model)
            print(f"✅ Created trader {name} {lastname} using {short_name}")
            traders.append(trader)
        except Exception as e:
            print(f"❌ Failed to create trader {name} {lastname}: {e}")
            continue
    
    if not traders:
        raise RuntimeError("No traders could be created successfully")
    
    return traders


async def run_every_n_minutes():
    #add_trace_processor(LogTracer())
    
    try:
        traders = create_traders()
    except Exception as e:
        print(f"❌ Failed to create traders: {e}")
        print("💡 Check your OpenRouter API key and internet connection")
        return
    
    print(f"\nTrading Setup:")
    print(f"- Using multiple models: {USE_MANY_MODELS}")
    print(f"- Run when market closed: {RUN_EVEN_WHEN_MARKET_IS_CLOSED}")
    print(f"- Run interval: {RUN_EVERY_N_MINUTES} minutes")
    print(f"- Active traders: {len(traders)}")
    print("-" * 50)
    
    while True:
        if RUN_EVEN_WHEN_MARKET_IS_CLOSED or is_market_open():
            print("\n🚀 Running all traders...")
            try:
                # Run traders with individual error handling
                results = await asyncio.gather(
                    *[trader.run() for trader in traders], 
                    return_exceptions=True
                )
                
                success_count = 0
                for i, result in enumerate(results):
                    if isinstance(result, Exception):
                        print(f"❌ Trader {traders[i].name} failed: {result}")
                    else:
                        success_count += 1
                
                print(f"✅ {success_count}/{len(traders)} traders completed successfully")
                
            except Exception as e:
                print(f"❌ Unexpected error during trading: {e}")
        else:
            print("📉 Market is closed, skipping run")
        
        print(f"💤 Sleeping for {RUN_EVERY_N_MINUTES} minutes...")
        await asyncio.sleep(RUN_EVERY_N_MINUTES * 60)


if __name__ == "__main__":
    print("🤖 AI Trading Scheduler - Free OpenRouter Models")
    print("=" * 55)
    print(f"Starting scheduler to run every {RUN_EVERY_N_MINUTES} minutes")
    
    if not openai_api_key:
        print("❌ Error: OPENAI_API_KEY (OpenRouter key) environment variable is required!")
        print("💡 Get your key from: https://openrouter.ai/keys")
        exit(1)
    
    if not validate_openrouter_key(openai_api_key):
        print("❌ Error: API key format invalid. OpenRouter keys should start with 'sk-or-v1-'")
        print("💡 Make sure you're using an OpenRouter key, not an OpenAI key")
        exit(1)
    
    try:
        asyncio.run(run_every_n_minutes())
    except KeyboardInterrupt:
        print("\n👋 Scheduler stopped by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        exit(1)