# Khoj Startup Script - All paths on D drive
# Run this from PowerShell

Write-Host "=== Starting Khoj with D drive paths ===" -ForegroundColor Green

# Set environment variables for D drive paths
$env:OLLAMA_MODELS = "D:\AI\Ollama"
$env:HF_HOME = "D:\AI\huggingface"
$env:HUGGINGFACE_HUB_CACHE = "D:\AI\huggingface"
$env:TRANSFORMERS_CACHE = "D:\AI\huggingface"
$env:HF_HUB_DISABLE_SYMLINKS_WARNING = "1"

# Khoj admin credentials
$env:KHOJ_ADMIN_EMAIL = "fredisusantokutim@gmail.com"
$env:KHOJ_ADMIN_PASSWORD = "khoj123"

# OpenAI API Key (optional - get from https://platform.openai.com/api-keys)
$env:OPENAI_API_KEY = "YOUR_OPENAI_API_KEY_HERE"

# Google OAuth (REQUIRED for login) - get from https://console.cloud.google.com/apis/credentials
$env:GOOGLE_CLIENT_ID = "YOUR_GOOGLE_CLIENT_ID_HERE"
$env:GOOGLE_CLIENT_SECRET = "YOUR_GOOGLE_CLIENT_SECRET_HERE"

Write-Host "Environment variables set:"
Write-Host "  GOOGLE_CLIENT_ID = $env:GOOGLE_CLIENT_ID"
Write-Host "  OLLAMA_MODELS = $env:OLLAMA_MODELS"
Write-Host "  HF_HOME = $env:HF_HOME"

# Check if Ollama is running, if not start it
$ollamaRunning = Get-Process -Name "ollama" -ErrorAction SilentlyContinue
if (-not $ollamaRunning) {
    Write-Host "Starting Ollama..." -ForegroundColor Yellow
    Start-Process ollama -ArgumentList "serve" -WindowStyle Hidden
    Start-Sleep 3
    Write-Host "Ollama started"
} else {
    Write-Host "Ollama already running"
}

# Activate virtual environment and start Khoj
cd "D:\AI\Khoj AI"
.\.venv\Scripts\Activate.ps1

Write-Host "Starting Khoj on port 42111..." -ForegroundColor Green
khoj --port 42111