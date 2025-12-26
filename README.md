# Module Extraction AI Agent

An AI-powered Streamlit application that extracts structured information from documentation-based help websites. The tool identifies key modules and submodules and generates detailed, accurate descriptions for each based on the content from provided URLs.

## Features

- Accepts one or more help documentation URLs as input
- Automatically crawls and processes content from all relevant pages
- Identifies and extracts:
  - Key modules representing major documentation categories
  - Submodules under each module
  - Detailed descriptions for both modules and submodules
- Returns structured JSON output

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd module_extractor
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_openai_api_key
# OR
ANTHROPIC_API_KEY=your_anthropic_api_key
```

## Usage

### Command Line:
```bash
python module_extractor.py --urls https://help.instagram.com
```

### Streamlit UI:
```bash
streamlit run app.py
```

## Output Format

The application outputs a JSON structure with modules, descriptions, and submodules:

```json
{
  {
    "module": "Module_1",
    "Description": "Detailed description of the module",
    "Submodules": {
      "submodule_1": "Detailed description of submodule 1",
      "submodule_2": "Detailed description of submodule 2"
    }
  }
}
```

## Testing

Test the application on these B2B company help docs:
1. https://support.neo.space/hc/en-us
2. https://wordpress.org/documentation/
3. https://help.zluri.com/
4. https://www.chargebee.com/docs/2.0/

Run the test script:
```bash
python test_extractor.py
```

Or test a single URL:
```bash
python test_extractor.py --url https://help.zluri.com/
```

## Architecture

- **Crawler**: Recursively crawls documentation pages
- **Content Processor**: Extracts and normalizes content
- **AI Agent**: Infers modules and submodules using LLM
- **Output Formatter**: Generates structured JSON

## Assumptions

1. Documentation sites follow standard HTML structure
2. Navigation links are accessible and follow consistent patterns
3. Content is primarily text-based with some HTML formatting
4. Modules can be inferred from section headings and content hierarchy

## Limitations

1. May struggle with JavaScript-rendered content (requires headless browser)
2. Deep nesting or sparse content may affect accuracy
3. Rate limiting on target websites may slow crawling
4. Some documentation formats may not be fully supported

