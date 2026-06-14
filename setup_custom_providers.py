import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import ChatModelOptions, OpenAIProcessorConversationConfig

print("=" * 60)
print("   CUSTOM PROVIDER SYSTEM")
print("=" * 60)

# Create a generic custom provider template
custom_providers = [
    {
        'name': 'Custom Provider 1',
        'description': 'Add your own API provider here',
        'base_url': 'https://api.example.com/v1',
        'api_key': 'your-api-key-here',
    },
    {
        'name': 'Custom Provider 2',
        'description': 'Add your own API provider here',
        'base_url': 'https://api.example2.com/v1',
        'api_key': 'your-api-key-here',
    },
    {
        'name': 'Custom Provider 3',
        'description': 'Add your own API provider here',
        'base_url': 'https://api.example3.com/v1',
        'api_key': 'your-api-key-here',
    },
]

for provider in custom_providers:
    obj, created = OpenAIProcessorConversationConfig.objects.get_or_create(
        name=provider['name'],
        defaults={
            'api_key': provider['api_key'],
            'api_base_url': provider['base_url']
        }
    )
    if created:
        print(f"\n✅ Created: {provider['name']}")
    else:
        print(f"\nℹ️  Already exists: {provider['name']}")

print("\n" + "=" * 60)
print("   HOW TO ADD CUSTOM PROVIDERS")
print("=" * 60)

print("""
📌 METHOD 1: Via Django Admin (Recommended)
──────────────────────────────────────────
1. Buka: http://127.0.0.1:42111/server/admin/
2. Login: fredisusantokutim@gmail.com / khoj123
3. Klik: "OpenAI Processor Conversation Configs"
4. Klik: "Add OpenAI Processor Conversation Config"
5. Isi:
   - Name: [Nama Provider]
   - API Key: [API Key dari provider]
   - API Base URL: [URL API provider]
6. Klik: "Save"
7. Klik: "Chat Model Options" → "Add"
8. Isi:
   - Chat Model: [nama model dari provider]
   - Model Type: openai
   - Max Prompt Size: 8192 (atau sesuai provider)
   - OpenAI Config: [pilih provider yang baru dibuat]
9. Klik: "Save"

📌 METHOD 2: Via Script
──────────────────────────────────────────
Jalankan script Python untuk menambah provider:

python add_custom_provider.py

📌 METHOD 3: Via Khoj Settings UI
──────────────────────────────────────────
1. Buka: http://127.0.0.1:42111/settings
2. Klik: "Model" atau "Providers"
3. Tambahkan provider baru
""")

print("=" * 60)
print("   POPULAR PROVIDERS TO ADD")
print("=" * 60)

popular_providers = """
┌─────────────────────────────────────────────────────────┐
│  PROVIDER          │  URL API                          │
├─────────────────────────────────────────────────────────┤
│  OpenAI            │  https://api.openai.com/v1        │
│  Anthropic (Claude)│  https://api.anthropic.com/v1     │
│  Google Gemini     │  https://generativelanguage.       │
│                    │  googleapis.com/v1                │
│  Cohere            │  https://api.cohere.ai/v1         │
│  AI21 Labs         │  https://api.ai21.com/v1          │
│  Replicate         │  https://api.replicate.com/v1     │
│  Anyscale          │  https://api.endpoints.anyscale.  │
│                    │  com/v1                           │
│  DeepInfra         │  https://api.deepinfra.com/v1     │
│  Fireworks         │  https://api.fireworks.ai/v1      │
│  Perplexity        │  https://api.perplexity.ai/v1     │
│  Voyage AI         │  https://api.voyageai.com/v1      │
│  xAI (Grok)        │  https://api.x.ai/v1              │
│  DeepSeek          │  https://api.deepseek.com/v1      │
│  Qwen (Alibaba)    │  https://dashscope.aliyuncs.      │
│                    │  com/compatible-mode/v1           │
│  Ollama (Local)    │  http://localhost:11434/v1         │
│  LM Studio (Local) │  http://localhost:1234/v1          │
│  vLLM (Local)      │  http://localhost:8000/v1          │
└─────────────────────────────────────────────────────────┘
"""
print(popular_providers)

print("=" * 60)
print("   CUSTOM PROVIDER TEMPLATE")
print("=" * 60)

template = """
# Script untuk menambah custom provider
# Simpan sebagai: add_custom_provider.py

import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import ChatModelOptions, OpenAIProcessorConversationConfig

# Ganti dengan informasi provider Anda
PROVIDER_NAME = "My Custom Provider"
API_KEY = "your-api-key-here"
API_BASE_URL = "https://api.example.com/v1"
MODEL_NAME = "model-name"
MAX_TOKENS = 8192

# Create provider config
config, created = OpenAIProcessorConversationConfig.objects.get_or_create(
    name=PROVIDER_NAME,
    defaults={
        'api_key': API_KEY,
        'api_base_url': API_BASE_URL
    }
)

if created:
    print(f"Created provider: {PROVIDER_NAME}")
else:
    config.api_key = API_KEY
    config.api_base_url = API_BASE_URL
    config.save()
    print(f"Updated provider: {PROVIDER_NAME}")

# Add model
model, created = ChatModelOptions.objects.get_or_create(
    chat_model=MODEL_NAME,
    defaults={
        'model_type': 'openai',
        'max_prompt_size': MAX_TOKENS,
        'openai_config': config
    }
)

if created:
    print(f"Added model: {MODEL_NAME}")
else:
    print(f"Model already exists: {MODEL_NAME}")

print("Done!")
"""
print(template)

# Save template
with open("D:/AI/Khoj AI/add_custom_provider.py", "w") as f:
    f.write(template)

print("\n✅ Template saved to: D:/AI/Khoj AI/add_custom_provider.py")
print("\nEdit the file with your provider details and run: python add_custom_provider.py")
