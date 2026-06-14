import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import ChatModelOptions, OpenAIProcessorConversationConfig

print("=== Adding Free AI Providers ===\n")

# 1. GROQ - Free tier, very fast inference
groq_config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name='Groq Free',
    defaults={
        'api_key': 'gsk_free_key_placeholder',  # User needs to get from https://console.groq.com
        'api_base_url': 'https://api.groq.com/openai/v1'
    }
)
if created:
    print("✅ Created Groq config")
else:
    print("ℹ️  Groq config already exists")

groq_models = [
    ('llama3-8b-8192', 8192),
    ('llama3-70b-8192', 8192),
    ('mixtral-8x7b-32768', 32768),
    ('gemma-7b-it', 8192),
    ('llama-3.1-8b-instant', 8192),
    ('llama-3.1-70b-versatile', 8192),
    ('llama-3.2-1b-preview', 8192),
    ('llama-3.2-3b-preview', 8192),
]

for model_name, max_tokens in groq_models:
    obj, created = ChatModelOptions.objects.get_or_create(
        chat_model=model_name,
        defaults={
            'model_type': 'openai',
            'max_prompt_size': max_tokens,
            'openai_config': groq_config
        }
    )
    if created:
        print(f"  ✅ Added Groq model: {model_name}")

# 2. OPENROUTER - Free models available
openrouter_config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name='OpenRouter Free',
    defaults={
        'api_key': 'sk-or-free_placeholder',  # User needs to get from https://openrouter.ai
        'api_base_url': 'https://openrouter.ai/api/v1'
    }
)
if created:
    print("✅ Created OpenRouter config")
else:
    print("ℹ️  OpenRouter config already exists")

openrouter_models = [
    ('meta-llama/llama-3-8b-instruct:free', 8192),
    ('meta-llama/llama-3-70b-instruct:free', 8192),
    ('mistralai/mistral-7b-instruct:free', 8192),
    ('google/gemma-7b-it:free', 8192),
    ('microsoft/phi-3-mini-128k-instruct:free', 128000),
    ('huggingfaceh4/zephyr-7b-beta:free', 4096),
    ('openchat/openchat-7b:free', 8192),
    ('nousresearch/nous-capybara-7b:free', 4096),
]

for model_name, max_tokens in openrouter_models:
    obj, created = ChatModelOptions.objects.get_or_create(
        chat_model=model_name,
        defaults={
            'model_type': 'openai',
            'max_prompt_size': max_tokens,
            'openai_config': openrouter_config
        }
    )
    if created:
        print(f"  ✅ Added OpenRouter model: {model_name}")

# 3. TOGETHER AI - Free tier
together_config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name='Together Free',
    defaults={
        'api_key': 'together_free_placeholder',  # User needs to get from https://api.together.xyz
        'api_base_url': 'https://api.together.xyz/v1'
    }
)
if created:
    print("✅ Created Together AI config")
else:
    print("ℹ️  Together AI config already exists")

together_models = [
    ('meta-llama/Llama-3-8b-chat-hf', 8192),
    ('meta-llama/Llama-3-70b-chat-hf', 8192),
    ('mistralai/Mistral-7B-Instruct-v0.2', 8192),
    ('google/gemma-7b-it', 8192),
    ('Qwen/Qwen1.5-7B-Chat', 8192),
    ('deepseek-ai/deepseek-coder-7b-instruct-v1.5', 8192),
]

for model_name, max_tokens in together_models:
    obj, created = ChatModelOptions.objects.get_or_create(
        chat_model=model_name,
        defaults={
            'model_type': 'openai',
            'max_prompt_size': max_tokens,
            'openai_config': together_config
        }
    )
    if created:
        print(f"  ✅ Added Together AI model: {model_name}")

# 4. HUGGINGFACE - Free inference API
hf_config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name='HuggingFace Free',
    defaults={
        'api_key': 'hf_free_placeholder',  # User needs to get from https://huggingface.co/settings/tokens
        'api_base_url': 'https://api-inference.huggingface.co/v1'
    }
)
if created:
    print("✅ Created HuggingFace config")
else:
    print("ℹ️  HuggingFace config already exists")

hf_models = [
    ('meta-llama/Llama-3-8B-Instruct', 8192),
    ('mistralai/Mistral-7B-Instruct-v0.2', 8192),
    ('google/gemma-7b-it', 8192),
    ('Qwen/Qwen1.5-7B-Chat', 8192),
    ('deepseek-ai/DeepSeek-V2-Lite-Chat', 8192),
]

for model_name, max_tokens in hf_models:
    obj, created = ChatModelOptions.objects.get_or_create(
        chat_model=model_name,
        defaults={
            'model_type': 'openai',
            'max_prompt_size': max_tokens,
            'openai_config': hf_config
        }
    )
    if created:
        print(f"  ✅ Added HuggingFace model: {model_name}")

# 5. MISTRAL - Free tier
mistral_config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name='Mistral Free',
    defaults={
        'api_key': 'mistral_free_placeholder',  # User needs to get from https://console.mistral.ai
        'api_base_url': 'https://api.mistral.ai/v1'
    }
)
if created:
    print("✅ Created Mistral config")
else:
    print("ℹ️  Mistral config already exists")

mistral_models = [
    ('mistral-tiny', 8192),
    ('mistral-small', 8192),
    ('mistral-medium', 8192),
    ('open-mistral-7b', 8192),
    ('open-mixtral-8x7b', 8192),
]

for model_name, max_tokens in mistral_models:
    obj, created = ChatModelOptions.objects.get_or_create(
        chat_model=model_name,
        defaults={
            'model_type': 'openai',
            'max_prompt_size': max_tokens,
            'openai_config': mistral_config
        }
    )
    if created:
        print(f"  ✅ Added Mistral model: {model_name}")

# Summary
print("\n=== Summary ===")
print(f"Total Chat Models: {ChatModelOptions.objects.count()}")
print(f"Total API Configs: {OpenAIProcessorConversationConfig.objects.count()}")

print("\n=== All Models ===")
for m in ChatModelOptions.objects.all():
    config_name = m.openai_config.name if m.openai_config else 'Local/Ollama'
    print(f"  {m.chat_model} ({m.model_type}) - {config_name}")
