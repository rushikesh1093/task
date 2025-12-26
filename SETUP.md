# Setup Instructions

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- API key for either OpenAI or Anthropic

## Installation Steps

### 1. Clone or Navigate to Project Directory

```bash
cd module_extractor
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the `module_extractor` directory:

```env
# For OpenAI
OPENAI_API_KEY=your_openai_api_key_here

# OR for Anthropic
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

**Note**: You only need one API key, but you can include both if you want to switch between providers.

### 5. Verify Installation

```bash
python -c "import streamlit; import requests; import bs4; print('All dependencies installed!')"
```

## Usage

### Option 1: Streamlit Web Interface (Recommended)

```bash
streamlit run app.py
```

Then open your browser to the URL shown (typically http://localhost:8501)

### Option 2: Command Line Interface

```bash
# Single URL
python module_extractor.py --urls https://help.instagram.com

# Multiple URLs
python module_extractor.py --urls https://help.instagram.com https://support.example.com

# With custom output file
python module_extractor.py --urls https://help.instagram.com --output my_output.json

# Using Anthropic instead of OpenAI
python module_extractor.py --urls https://help.instagram.com --provider anthropic

# Limit pages crawled
python module_extractor.py --urls https://help.instagram.com --max-pages 50
```

### Option 3: Test Script

```bash
# Test all sample URLs
python test_extractor.py

# Test single URL
python test_extractor.py --url https://help.zluri.com/

# Use Anthropic
python test_extractor.py --provider anthropic
```

## Troubleshooting

### Issue: ModuleNotFoundError

**Solution**: Make sure you've activated your virtual environment and installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: API Key Error

**Solution**: 
1. Check that your `.env` file exists in the project root
2. Verify the API key is correct
3. Make sure the key name matches: `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`

### Issue: Connection Errors

**Solution**: 
- Check your internet connection
- Some sites may block automated crawlers
- Try increasing the crawl delay in the Streamlit UI

### Issue: No Modules Extracted

**Solution**:
- Verify the URL is accessible
- Check that the site has documentation content
- Try increasing `max-pages` parameter
- Some sites may require JavaScript (not supported yet)

### Issue: Rate Limiting

**Solution**:
- Increase the crawl delay in Streamlit UI
- Reduce `max-pages` parameter
- Wait and try again later

## Project Structure

```
module_extractor/
├── app.py                 # Streamlit web interface
├── module_extractor.py    # Main CLI script
├── crawler.py             # Web crawler implementation
├── ai_agent.py            # AI agent for module extraction
├── test_extractor.py      # Test script
├── requirements.txt       # Python dependencies
├── README.md              # Main documentation
├── ARCHITECTURE.md        # Architecture overview
├── ASSUMPTIONS.md         # Assumptions and design decisions
├── SETUP.md               # This file
├── .gitignore            # Git ignore rules
├── .env                  # Environment variables (create this)
└── output/               # Output directory for JSON files
```

## Next Steps

1. Run the Streamlit app: `streamlit run app.py`
2. Test with sample URLs from the README
3. Review the extracted modules
4. Download JSON output for further analysis

## Support

For issues or questions, please refer to:
- README.md for general information
- ARCHITECTURE.md for technical details
- ASSUMPTIONS.md for design decisions

