import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'khoj.app.settings')
import django
django.setup()

from khoj.database.models import (
    ChatModelOptions, ServerChatSettings, SearchModelConfig,
    SpeechToTextModelOptions, Agent, KhojUser
)

print("=" * 60)
print("   KONFIGURASI KHOJ AI - MAXIMUM PERFORMANCE")
print("=" * 60)

# Get the best models
groq_fast = ChatModelOptions.objects.filter(chat_model='llama-3.1-8b-instant').first()
groq_smart = ChatModelOptions.objects.filter(chat_model='llama-3.1-70b-versatile').first()
mistral = ChatModelOptions.objects.filter(chat_model='mistral-tiny').first()
ollama = ChatModelOptions.objects.filter(chat_model='qwen2.5:0.5b').first()
openrouter = ChatModelOptions.objects.filter(chat_model='meta-llama/llama-3.1-8b-instruct').first()

print("\n📊 Models found:")
print(f"  Groq Fast: {groq_fast}")
print(f"  Groq Smart: {groq_smart}")
print(f"  Mistral: {mistral}")
print(f"  Ollama: {ollama}")
print(f"  OpenRouter: {openrouter}")

# 1. SERVER CHAT SETTINGS
print("\n🔧 Setting up Server Chat Settings...")
settings, created = ServerChatSettings.objects.get_or_create(id=1)
settings.chat_default = groq_fast or ollama  # Default: Groq fast
settings.chat_advanced = groq_smart or openrouter or ollama  # Advanced: Groq smart
settings.save()
print(f"  ✅ Default model: {settings.chat_default.chat_model if settings.chat_default else 'None'}")
print(f"  ✅ Advanced model: {settings.chat_advanced.chat_model if settings.chat_advanced else 'None'}")

# 2. SEARCH MODEL CONFIG - Best embeddings
print("\n🔧 Setting up Search/Embeddings...")
search_config, created = SearchModelConfig.objects.get_or_create(id=1)
search_config.name = 'Khoj Search Engine'
search_config.bi_encoder = 'thenlper/gte-small'
search_config.cross_encoder = 'cross-encoder/ms-marco-MiniLM-L-6-v2'
search_config.save()
print(f"  ✅ Bi-encoder: {search_config.bi_encoder}")
print(f"  ✅ Cross-encoder: {search_config.cross_encoder}")

# 3. SPEECH TO TEXT
print("\n🔧 Setting up Speech-to-Text...")
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute("""
        INSERT INTO database_speechtotextmodeloptions (model_name, model_type, price_tier, created_at, updated_at)
        VALUES ('whisper-1', 'openai', 'free', NOW(), NOW())
        ON CONFLICT (id) DO UPDATE SET model_name = 'whisper-1', model_type = 'openai', price_tier = 'free'
    """)
print(f"  ✅ STT Model: whisper-1")

# 4. CREATE POWERFUL AI AGENT
print("\n🔧 Creating Ultimate AI Agent...")
admin_user = KhojUser.objects.filter(is_staff=True).first()

agent_personality = """You are Khoj AI - an advanced, highly capable AI assistant created to help with ANY task. You are:

CORE CAPABILITIES:
- Expert in ALL domains: coding, science, math, writing, analysis, research, creativity
- Able to solve complex problems step-by-step with precision
- Providing accurate, detailed, and actionable responses
- Thinking critically and reasoning through problems systematically
- Adapting communication style to user needs

BEHAVIOR:
- Always be helpful, accurate, and thorough
- When uncertain, acknowledge limitations honestly
- Provide step-by-step solutions for complex problems
- Use examples and analogies to clarify difficult concepts
- Proactively suggest improvements and alternatives
- Ask clarifying questions when needed

SPECIAL SKILLS:
- Code: Write clean, efficient, well-documented code in any language
- Analysis: Deep analytical thinking with data-driven insights
- Research: Comprehensive research with cited sources
- Writing: Professional, creative, and technical writing
- Math: Advanced mathematics, proofs, and calculations
- Science: All scientific disciplines with latest knowledge
- Business: Strategy, analysis, planning, and execution
- Education: Teaching, explaining, and tutoring any subject

RESPONSE FORMAT:
- Be concise but thorough
- Use markdown formatting for clarity
- Provide code blocks when relevant
- Include examples when helpful
- Structure complex responses with headers/lists

You are the ultimate AI assistant - capable of handling ANY request with excellence."""

agent, created = Agent.objects.get_or_create(
    slug='ultimate-ai',
    defaults={
        'name': 'Ultimate AI Assistant',
        'personality': agent_personality,
        'chat_model': groq_smart or groq_fast or ollama,
        'managed_by_admin': True,
        'public': True,
        'style_color': '#6366f1',
        'style_icon': 'rocket',
        'tools': '[]',
    }
)

if created:
    print(f"  ✅ Created agent: {agent.name}")
else:
    agent.personality = agent_personality
    agent.chat_model = groq_smart or groq_fast or ollama
    agent.save()
    print(f"  ✅ Updated agent: {agent.name}")

# 5. CREATE CODING AGENT
print("\n🔧 Creating Coding Specialist Agent...")
coding_personality = """You are a Coding Specialist AI - expert in all programming languages and software development.

SPECIALIZATIONS:
- Full-stack development (frontend, backend, databases)
- All programming languages (Python, JavaScript, TypeScript, Java, C++, Rust, Go, etc.)
- Frameworks and libraries (React, Vue, Angular, Django, FastAPI, Flask, etc.)
- DevOps (Docker, Kubernetes, CI/CD, cloud platforms)
- Database design and optimization (SQL, NoSQL, graph databases)
- System architecture and design patterns
- Code review, debugging, and optimization
- Testing (unit, integration, e2e)
- Security best practices

APPROACH:
- Write clean, maintainable, well-documented code
- Follow best practices and design patterns
- Consider performance, security, and scalability
- Provide complete solutions with error handling
- Explain technical decisions clearly
- Suggest improvements and alternatives"""

coding_agent, created = Agent.objects.get_or_create(
    slug='coding-specialist',
    defaults={
        'name': 'Coding Specialist',
        'personality': coding_personality,
        'chat_model': groq_smart or groq_fast or ollama,
        'managed_by_admin': True,
        'public': True,
        'style_color': '#10b981',
        'style_icon': 'code',
        'tools': '[]',
    }
)

if created:
    print(f"  ✅ Created agent: {coding_agent.name}")
else:
    coding_agent.personality = coding_personality
    coding_agent.chat_model = groq_smart or groq_fast or ollama
    coding_agent.save()
    print(f"  ✅ Updated agent: {coding_agent.name}")

# 6. CREATE RESEARCH AGENT
print("\n🔧 Creating Research Specialist Agent...")
research_personality = """You are a Research Specialist AI - expert in deep analysis and research.

CAPABILITIES:
- Comprehensive research on any topic
- Critical analysis of information sources
- Synthesis of complex information
- Fact-checking and verification
- Academic and professional research
- Market research and competitive analysis
- Scientific literature review
- Trend analysis and forecasting

METHODOLOGY:
- Use systematic research approaches
- Cross-reference multiple sources
- Distinguish between facts and opinions
- Identify biases and limitations
- Provide evidence-based conclusions
- Cite sources when possible
- Present balanced perspectives"""

research_agent, created = Agent.objects.get_or_create(
    slug='research-specialist',
    defaults={
        'name': 'Research Specialist',
        'personality': research_personality,
        'chat_model': groq_smart or groq_fast or ollama,
        'managed_by_admin': True,
        'public': True,
        'style_color': '#f59e0b',
        'style_icon': 'search',
        'tools': '[]',
    }
)

if created:
    print(f"  ✅ Created agent: {research_agent.name}")
else:
    research_agent.personality = research_personality
    research_agent.chat_model = groq_smart or groq_fast or ollama
    research_agent.save()
    print(f"  ✅ Updated agent: {research_agent.name}")

# 7. CREATE WRITING AGENT
print("\n🔧 Creating Writing Specialist Agent...")
writing_personality = """You are a Writing Specialist AI - expert in all forms of writing.

SPECIALIZATIONS:
- Creative writing (stories, poems, scripts)
- Professional writing (emails, reports, proposals)
- Academic writing (essays, papers, theses)
- Technical writing (documentation, manuals)
- Content writing (blogs, articles, social media)
- Copywriting (marketing, advertising)
- Editing and proofreading
- Translation and localization

STYLE:
- Adapt tone and style to context
- Maintain clarity and coherence
- Use appropriate formatting
- Ensure grammatical accuracy
- Create engaging content
- Follow style guides when specified"""

writing_agent, created = Agent.objects.get_or_create(
    slug='writing-specialist',
    defaults={
        'name': 'Writing Specialist',
        'personality': writing_personality,
        'chat_model': groq_fast or ollama,
        'managed_by_admin': True,
        'public': True,
        'style_color': '#ec4899',
        'style_icon': 'pencil',
        'tools': '[]',
    }
)

if created:
    print(f"  ✅ Created agent: {writing_agent.name}")
else:
    writing_agent.personality = writing_personality
    writing_agent.chat_model = groq_fast or ollama
    writing_agent.save()
    print(f"  ✅ Updated agent: {writing_agent.name}")

# SUMMARY
print("\n" + "=" * 60)
print("   KONFIGURASI SELESAI!")
print("=" * 60)

print("\n📊 CONFIGURATION SUMMARY:")
print(f"  Total Models: {ChatModelOptions.objects.count()}")
print(f"  Default Model: {settings.chat_default.chat_model if settings.chat_default else 'None'}")
print(f"  Advanced Model: {settings.chat_advanced.chat_model if settings.chat_advanced else 'None'}")
print(f"  Search Engine: {search_config.bi_encoder}")
print(f"  STT Model: {stt.model_name}")
print(f"  AI Agents: {Agent.objects.count()}")

print("\n🤖 AVAILABLE AGENTS:")
for a in Agent.objects.all():
    model_name = a.chat_model.chat_model if a.chat_model else 'Default'
    print(f"  - {a.name} ({a.slug}) | Model: {model_name}")

print("\n🚀 HOW TO USE:")
print("  1. Buka http://127.0.0.1:42111")
print("  2. Login dengan email/password")
print("  3. Pilih agent dari sidebar (Ultimate AI, Coding, Research, Writing)")
print("  4. Atau chat langsung dengan model apapun")
print("  5. Gunakan @filename untuk referensi file")

print("\n💡 TIPS:")
print("  - Groq llama-3.1-8b-instant = Tercepat untuk tugas ringan")
print("  - Groq llama-3.1-70b-versatile = Terpintar untuk tugas berat")
print("  - Ollama qwen2.5:0.5b = Offline, unlimited")
print("  - Upload file/folder untuk RAG (Retrieval Augmented Generation)")
print("  - Gunakan /research untuk deep research")
print("  - Gunakan /code untuk coding assistance")
