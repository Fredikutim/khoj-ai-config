
# Script untuk menambah custom provider
# Simpan sebagai: add_custom_provider.py

import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import ChatModelOptions, OpenAIProcessorConversationConfig

# Ganti dengan informasi provider Anda
PROVIDER_NAME = "My Custom Provider"
API_KEY = "YOUR_API_KEY_HERE"  # Get from provider dashboard
API_BASE_URL = "https://api.example.com/v1"  # Provider API URL
MODEL_NAME = "model-name"  # Model name from provider
MAX_TOKENS = 8192  # Max tokens for the model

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
