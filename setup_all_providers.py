import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import ChatModelOptions, OpenAIProcessorConversationConfig

print("=" * 60)
print("   SETUP ALL FREE AI PROVIDERS")
print("=" * 60)

# Provider configurations
providers = {
    'Groq': {
        'url': 'https://console.groq.com/keys',
        'base_url': 'https://api.groq.com/openai/v1',
        'api_key': 'gsk_UPDATE_ME_FROM_GROQ_CONSOLE',
        'models': [
            ('llama3-8b-8192', 8192),
            ('llama3-70b-8192', 8192),
            ('mixtral-8x7b-32768', 32768),
            ('gemma-7b-it', 8192),
            ('llama-3.1-8b-instant', 8192),
            ('llama-3.1-70b-versatile', 8192),
            ('llama-3.2-1b-preview', 8192),
            ('llama-3.2-3b-preview', 8192),
        ]
    },
    'OpenRouter': {
        'url': 'https://openrouter.ai/keys',
        'base_url': 'https://openrouter.ai/api/v1',
        'api_key': 'sk-or-UPDATE_ME_FROM_OPENROUTER',
        'models': [
            ('meta-llama/llama-3-8b-instruct:free', 8192),
            ('meta-llama/llama-3-70b-instruct:free', 8192),
            ('mistralai/mistral-7b-instruct:free', 8192),
            ('google/gemma-7b-it:free', 8192),
            ('microsoft/phi-3-mini-128k-instruct:free', 128000),
            ('huggingfaceh4/zephyr-7b-beta:free', 4096),
            ('openchat/openchat-7b:free', 8192),
            ('nousresearch/nous-capybara-7b:free', 4096),
        ]
    },
    'Together': {
        'url': 'https://api.together.xyz/settings/api-keys',
        'base_url': 'https://api.together.xyz/v1',
        'api_key': 'together_UPDATE_ME_FROM_TOGETHER',
        'models': [
            ('meta-llama/Llama-3-8b-chat-hf', 8192),
            ('meta-llama/Llama-3-70b-chat-hf', 8192),
            ('mistralai/Mistral-7B-Instruct-v0.2', 8192),
            ('google/gemma-7b-it', 8192),
            ('Qwen/Qwen1.5-7B-Chat', 8192),
            ('deepseek-ai/deepseek-coder-7b-instruct-v1.5', 8192),
        ]
    },
    'HuggingFace': {
        'url': 'https://huggingface.co/settings/tokens',
        'base_url': 'https://api-inference.huggingface.co/v1',
        'api_key': 'hf_UPDATE_ME_FROM_HUGGINGFACE',
        'models': [
            ('meta-llama/Llama-3-8B-Instruct', 8192),
            ('mistralai/Mistral-7B-Instruct-v0.2', 8192),
            ('google/gemma-7b-it', 8192),
            ('Qwen/Qwen1.5-7B-Chat', 8192),
            ('deepseek-ai/DeepSeek-V2-Lite-Chat', 8192),
        ]
    },
    'Mistral': {
        'url': 'https://console.mistral.ai/api-keys/',
        'base_url': 'https://api.mistral.ai/v1',
        'api_key': 'mistral_UPDATE_ME_FROM_MISTRAL',
        'models': [
            ('mistral-tiny', 8192),
            ('mistral-small', 8192),
            ('mistral-medium', 8192),
            ('open-mistral-7b', 8192),
            ('open-mixtral-8x7b', 8192),
        ]
    },
}

print("\n📌 LANGKAH SETUP:")
print("-" * 60)
print("1. Daftar di setiap provider (link di bawah)")
print("2. Dapatkan API Key dari masing-masing")
print("3. Update API Key di Django Admin")
print("-" * 60)

for provider_name, config in providers.items():
    print(f"\n🔧 Setting up {provider_name}...")
    
    # Create or update config
    obj, created = OpenAIProcessorConversationConfig.objects.update_or_create(
        name=f'{provider_name} Free',
        defaults={
            'api_key': config['api_key'],
            'api_base_url': config['base_url']
        }
    )
    
    if created:
        print(f"  ✅ Created {provider_name} config")
    else:
        print(f"  ✅ Updated {provider_name} config")
    
    # Add models
    for model_name, max_tokens in config['models']:
        obj_model, created = ChatModelOptions.objects.get_or_create(
            chat_model=model_name,
            defaults={
                'model_type': 'openai',
                'max_prompt_size': max_tokens,
                'openai_config': obj
            }
        )
        if created:
            print(f"    ✅ Added: {model_name}")

print("\n" + "=" * 60)
print("   SETUP SELESAI!")
print("=" * 60)

print("\n📊 SUMMARY:")
print(f"Total API Configs: {OpenAIProcessorConversationConfig.objects.count()}")
print(f"Total Chat Models: {ChatModelOptions.objects.count()}")

print("\n" + "=" * 60)
print("   CARA UPDATE API KEY:")
print("=" * 60)
print("""
1. Buka http://127.0.0.1:42111/server/admin/
2. Login: fredisusantokutim@gmail.com / khoj123
3. Klik 'OpenAI Processor Conversation Configs'
4. Edit setiap provider dan ganti API Key

LINK DAFTAR PROVIDER GRATIS:
""")
for provider_name, config in providers.items():
    print(f"  {provider_name}: {config['url']}")

print("\n" + "=" * 60)
print("   CARA PAKAI:")
print("=" * 60)
print("""
1. Buka http://127.0.0.1:42111
2. Login dengan email/password
3. Di chat, pilih model dari dropdown
4. Mulai chat!

REKOMENDASI PROVIDER:
- Groq = Tercepat (recommended untuk mulai)
- OpenRouter = Banyak model gratis
- Together = $25 credit gratis
- HuggingFace = Gratis forever
- Mistral = Gratis, model bagus
- Ollama = Offline, unlimited
""")
