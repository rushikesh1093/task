# Architecture Overview

## System Design

The Module Extraction AI Agent is built with a modular architecture that separates concerns into distinct components:

### Components

1. **Crawler (`crawler.py`)**
   - Handles web crawling and content extraction
   - Validates URLs and manages crawling queue
   - Extracts meaningful content while filtering out navigation, headers, footers
   - Implements rate limiting and error handling

2. **AI Agent (`ai_agent.py`)**
   - Interfaces with LLM providers (OpenAI/Anthropic)
   - Extracts modules and submodules from content
   - Implements deduplication logic
   - Handles prompt engineering and response parsing

3. **Module Extractor (`module_extractor.py`)**
   - Orchestrates the crawling and extraction process
   - Provides command-line interface
   - Manages output formatting

4. **Streamlit App (`app.py`)**
   - Provides user-friendly web interface
   - Real-time progress tracking
   - Interactive module browsing
   - JSON download functionality

## Data Flow

```
URLs Input
    ↓
DocumentationCrawler
    ↓
Content Extraction (HTML → Text)
    ↓
Content Aggregation
    ↓
AI Agent (LLM Processing)
    ↓
Module/Submodule Extraction
    ↓
Deduplication
    ↓
JSON Output
```

## Design Decisions

### 1. Content Extraction Strategy
- **Decision**: Extract main content areas, headings, and lists while filtering navigation
- **Rationale**: Focus on actual documentation content, not site structure
- **Trade-off**: May miss some content in non-standard layouts

### 2. AI Provider Flexibility
- **Decision**: Support both OpenAI and Anthropic
- **Rationale**: Allows users to choose based on availability and preference
- **Trade-off**: Requires maintaining compatibility with both APIs

### 3. Deduplication Approach
- **Decision**: Simple word-overlap based similarity
- **Rationale**: Fast and effective for most cases
- **Trade-off**: Could be enhanced with semantic embeddings for better accuracy

### 4. Crawling Limits
- **Decision**: Configurable max pages and delay
- **Rationale**: Balance between completeness and performance/rate limiting
- **Trade-off**: May miss some content if limit is too low

## Assumptions

1. Documentation sites use standard HTML structure
2. Main content is accessible without JavaScript rendering (static HTML)
3. Navigation links follow consistent patterns
4. Content is primarily text-based
5. Modules can be inferred from section structure and content

## Limitations

1. **JavaScript-rendered content**: Requires headless browser (not implemented)
2. **Deep nesting**: Very deep hierarchies may not be fully captured
3. **Sparse content**: Pages with little content may produce poor results
4. **Rate limiting**: Target sites may rate limit aggressive crawling
5. **Language**: Optimized for English documentation

## Future Enhancements

1. **Headless Browser Support**: Use Selenium/Playwright for JS-rendered content
2. **Semantic Deduplication**: Use embeddings for better similarity detection
3. **Caching**: Cache crawled content and AI responses
4. **Multi-language Support**: Handle documentation in multiple languages
5. **Confidence Scores**: Add confidence metrics for extracted modules
6. **API Endpoint**: Expose functionality via REST API
7. **Docker Support**: Containerize for easy deployment

