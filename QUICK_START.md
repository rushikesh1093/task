# Quick Start Guide

## ✅ Setup Complete!

All dependencies have been installed successfully. Here's what's been done:

1. ✅ Created `.env` file template
2. ✅ Installed all Python dependencies
3. ✅ Verified project structure

## 🔑 Next Step: Add Your API Key

**IMPORTANT**: You need to add your API key to the `.env` file before running the app.

### Option 1: Edit .env file manually
1. Open the `.env` file in the project directory
2. Replace `your_openai_api_key_here` with your actual OpenAI API key
   OR
3. Replace `your_anthropic_api_key_here` with your actual Anthropic API key

Example:
```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
```

### Option 2: Set environment variable (temporary)
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

## 🚀 Running the Application

### Option 1: Streamlit Web Interface (Recommended)

```powershell
streamlit run app.py
```

This will:
- Start a local web server
- Open your browser automatically
- Show a user-friendly interface

### Option 2: Command Line Interface

```powershell
# Single URL
python module_extractor.py --urls https://help.instagram.com

# Multiple URLs
python module_extractor.py --urls https://help.instagram.com https://support.example.com

# Custom output file
python module_extractor.py --urls https://help.instagram.com --output my_output.json
```

### Option 3: Test Script

```powershell
# Test all sample URLs
python test_extractor.py

# Test single URL
python test_extractor.py --url https://help.zluri.com/
```

## 📝 Sample URLs to Test

Try these B2B company help docs:
1. https://support.neo.space/hc/en-us
2. https://wordpress.org/documentation/
3. https://help.zluri.com/
4. https://www.chargebee.com/docs/2.0/

## 🐛 Troubleshooting

### "API Key not found" error
- Make sure you've added your API key to the `.env` file
- Check that the key name matches exactly: `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`

### "Module not found" error
- Make sure you're in the correct directory: `module_extractor`
- Try: `pip install -r requirements.txt` again

### Connection errors
- Check your internet connection
- Some sites may block automated crawlers
- Try increasing the crawl delay in the Streamlit UI

## 📚 More Information

- **README.md** - Full documentation
- **SETUP.md** - Detailed setup instructions
- **ARCHITECTURE.md** - Technical architecture
- **ASSUMPTIONS.md** - Design decisions

## 🎯 Ready to Go!

Once you've added your API key, you're ready to run the app!

```powershell
streamlit run app.py
```

