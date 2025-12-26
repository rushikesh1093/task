"""
Streamlit application for Module Extraction AI Agent.
"""

import streamlit as st
import json
import logging
from typing import List, Dict
from crawler import DocumentationCrawler
from ai_agent import ModuleExtractionAgent
from module_extractor import ModuleExtractor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Module Extraction AI Agent",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Module Extraction AI Agent")
st.markdown("Extract structured modules and submodules from documentation websites")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    
    # AI Provider selection
    ai_provider = st.selectbox(
        "AI Provider",
        ["openai", "anthropic"],
        help="Choose the AI provider for module extraction"
    )
    
    # Max pages
    max_pages = st.slider(
        "Maximum Pages to Crawl",
        min_value=10,
        max_value=200,
        value=50,
        step=10,
        help="Limit the number of pages to crawl per URL"
    )
    
    # Delay between requests
    crawl_delay = st.slider(
        "Crawl Delay (seconds)",
        min_value=0.5,
        max_value=3.0,
        value=1.0,
        step=0.1,
        help="Delay between requests to avoid rate limiting"
    )

# Main content area
st.markdown("### Input URLs")
url_input = st.text_area(
    "Enter one or more documentation URLs (one per line)",
    height=100,
    placeholder="https://help.instagram.com\nhttps://support.example.com"
)

# Process button
if st.button("🚀 Extract Modules", type="primary"):
    if not url_input.strip():
        st.error("Please enter at least one URL")
    else:
        # Parse URLs
        urls = [url.strip() for url in url_input.strip().split('\n') if url.strip()]
        
        if not urls:
            st.error("No valid URLs found")
        else:
            # Initialize progress
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Step 1: Crawling
                status_text.text("🕷️ Crawling documentation pages...")
                progress_bar.progress(20)
                
                all_content = []
                for i, url in enumerate(urls):
                    status_text.text(f"🕷️ Crawling {url} ({i+1}/{len(urls)})...")
                    crawler = DocumentationCrawler(url, max_pages=max_pages, delay=crawl_delay)
                    pages = crawler.crawl()
                    content = crawler.get_all_content()
                    all_content.append(content)
                
                progress_bar.progress(50)
                
                # Step 2: AI Extraction
                status_text.text("🤖 Extracting modules using AI...")
                progress_bar.progress(60)
                
                extractor = ModuleExtractor(ai_provider=ai_provider, max_pages=max_pages)
                combined_content = "\n\n".join(all_content)
                
                agent = ModuleExtractionAgent(provider=ai_provider)
                modules = agent.extract_modules(combined_content)
                modules = agent.deduplicate_modules(modules)
                
                progress_bar.progress(90)
                
                # Step 3: Display results
                status_text.text("✅ Extraction complete!")
                progress_bar.progress(100)
                
                if modules:
                    st.success(f"✅ Successfully extracted {len(modules)} modules!")
                    
                    # Display modules
                    st.markdown("### 📊 Extracted Modules")
                    
                    for idx, module in enumerate(modules, 1):
                        with st.expander(f"📦 {module.get('module', 'Unknown Module')}", expanded=idx == 1):
                            st.markdown(f"**Description:** {module.get('Description', 'No description available')}")
                            
                            submodules = module.get('Submodules', {})
                            if submodules:
                                st.markdown("**Submodules:**")
                                for sub_name, sub_desc in submodules.items():
                                    st.markdown(f"- **{sub_name}**: {sub_desc}")
                            else:
                                st.info("No submodules found for this module")
                    
                    # JSON output
                    st.markdown("### 📄 JSON Output")
                    json_output = json.dumps(modules, indent=2, ensure_ascii=False)
                    st.code(json_output, language='json')
                    
                    # Download button
                    st.download_button(
                        label="📥 Download JSON",
                        data=json_output,
                        file_name="modules_output.json",
                        mime="application/json"
                    )
                    
                    # Statistics
                    st.markdown("### 📈 Statistics")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Modules", len(modules))
                    with col2:
                        total_submodules = sum(len(m.get('Submodules', {})) for m in modules)
                        st.metric("Total Submodules", total_submodules)
                    with col3:
                        st.metric("URLs Processed", len(urls))
                
                else:
                    st.warning("⚠️ No modules extracted. Please check the URLs and try again.")
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                logger.error(f"Error in extraction: {e}", exc_info=True)
                progress_bar.progress(0)
                status_text.text("")

# Instructions
with st.expander("📖 Instructions"):
    st.markdown("""
    ### How to Use
    
    1. **Enter URLs**: Paste one or more documentation URLs in the text area (one per line)
    2. **Configure**: Adjust settings in the sidebar if needed
    3. **Extract**: Click the "Extract Modules" button
    4. **Review**: Browse the extracted modules and submodules
    5. **Download**: Download the JSON output for further use
    
    ### Example URLs to Test
    
    - https://support.neo.space/hc/en-us
    - https://wordpress.org/documentation/
    - https://help.zluri.com/
    - https://www.chargebee.com/docs/2.0/
    
    ### Requirements
    
    - Set up your API key in a `.env` file:
      - `OPENAI_API_KEY=your_key` (for OpenAI)
      - `ANTHROPIC_API_KEY=your_key` (for Anthropic)
    """)

# Footer
st.markdown("---")
st.markdown("**Module Extraction AI Agent** - Powered by AI")

