# Khoj AI Configuration - Maximum Performance Setup

## Overview
Complete Khoj AI setup with 28+ AI models from 6 providers, Claude-level reasoning, and document generation capabilities.

## Features
- **28 AI Models** from 6 providers (Groq, OpenRouter, Mistral, HuggingFace, Together, Ollama)
- **6 AI Agents** with specialized personalities
- **Document Generator** (Word, Excel, PowerPoint, PDF)
- **Custom Provider System** - Add any AI provider
- **Claude-level Reasoning** capabilities
- **Local AI** with Ollama (qwen2.5:0.5b)

## Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/Fredikutim/khoj-ai-config.git
cd khoj-ai-config
```

### 2. Setup Virtual Environment
```bash
py -m venv .venv
.\.venv\Scripts\activate
pip install khoj-assistant python-docx openpyxl python-pptx reportlab fpdf2
```

### 3. Configure API Keys
Edit `start_khoj.ps1` and replace placeholder values with your actual API keys:
- Groq: https://console.groq.com/keys
- OpenRouter: https://openrouter.ai/keys
- Mistral: https://console.mistral.ai/api-keys/
- HuggingFace: https://huggingface.co/settings/tokens

### 4. Start Khoj
```powershell
.\start_khoj.ps1
```

### 5. Access Khoj
- URL: http://127.0.0.1:42111
- Login: your-email / your-password

## Files

| File | Description |
|------|-------------|
| `start_khoj.ps1` | Startup script with environment variables |
| `setup_all_providers.py` | Setup all free AI providers |
| `configure_ultimate.py` | Configure Ultimate AI Agent |
| `configure_enhanced.py` | Enhanced Claude-level capabilities |
| `setup_custom_providers.py` | Custom provider system |
| `add_custom_provider.py` | Template for adding new providers |

## AI Providers

| Provider | Free? | Speed | Models |
|----------|-------|-------|--------|
| Groq | ✅ | ⚡ Fastest | llama-3.1-8b-instant, llama-3.1-70b-versatile |
| OpenRouter | ✅ | Medium | llama-3.1-8b-instruct, deepseek-r1 |
| Mistral | ✅ | Fast | mistral-tiny, mistral-small |
| HuggingFace | ✅ | Slow | Various models |
| Together | ✅ | Medium | $25 credit |
| Ollama | ✅ | Local | qwen2.5:0.5b |

## AI Agents

| Agent | Model | Specialty |
|-------|-------|-----------|
| Ultimate AI Assistant | llama-3.1-70b-versatile | All tasks, Claude-level reasoning |
| Coding Specialist | llama-3.1-70b-versatile | Programming, debugging |
| Research Specialist | llama-3.1-70b-versatile | Deep research, analysis |
| Writing Specialist | llama-3.1-8b-instant | Creative writing |
| Document Specialist | llama-3.1-8b-instant | Generate Word, Excel, PPT, PDF |

## Document Generation

Generate professional documents:
- **Word**: "Create Word document: Project Proposal"
- **Excel**: "Generate Excel: Sales Report"
- **PowerPoint**: "Make PowerPoint: Company Overview"
- **PDF**: "Generate PDF: Invoice"

## Custom Providers

Add any AI provider via Django Admin:
1. Go to http://127.0.0.1:42111/server/admin/
2. Login with your credentials
3. Click "OpenAI Processor Conversation Configs"
4. Add new provider with API key and base URL

## License

MIT License
