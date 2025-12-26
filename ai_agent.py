"""
AI Agent for module and submodule extraction.
Uses LLM to infer structure from crawled content.
"""

import os
import json
import logging
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Try to import OpenAI
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Try to import Anthropic
try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ModuleExtractionAgent:
    """AI agent that extracts modules and submodules from documentation."""
    
    def __init__(self, provider: str = "openai"):
        """
        Initialize the AI agent.
        
        Args:
            provider: "openai" or "anthropic"
        """
        self.provider = provider
        
        if provider == "openai" and OPENAI_AVAILABLE:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            self.client = OpenAI(api_key=api_key)
            # Using GPT-3.5 Turbo for cost efficiency (20x cheaper than GPT-4)
            # Change to "gpt-4-turbo-preview" for better accuracy if needed
            self.model = "gpt-3.5-turbo"
        elif provider == "anthropic" and ANTHROPIC_AVAILABLE:
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
            self.client = Anthropic(api_key=api_key)
            # Using Claude Sonnet for cost efficiency (cheaper than Opus)
            # Change to "claude-3-opus-20240229" for better accuracy if needed
            self.model = "claude-3-sonnet-20240229"
        else:
            raise ValueError(f"Provider {provider} not available. Install openai or anthropic package.")
    
    def extract_modules(self, content: str, max_modules: int = 20) -> List[Dict]:
        """
        Extract modules and submodules from documentation content.
        
        Args:
            content: Full text content from crawled pages
            max_modules: Maximum number of modules to extract
            
        Returns:
            List of dictionaries with module, description, and submodules
        """
        # Truncate content if too long (keep first and last parts)
        max_chars = 200000  # Approximate token limit
        if len(content) > max_chars:
            content = content[:max_chars//2] + "\n\n[... content truncated ...]\n\n" + content[-max_chars//2:]
        
        prompt = f"""You are an expert at analyzing documentation and extracting structured information.

Analyze the following documentation content and identify:
1. Top-level modules (major functional areas or categories)
2. Submodules under each module (specific features or functions)
3. Detailed descriptions for each module and submodule

Guidelines:
- Modules should represent major functional areas (e.g., "Account Management", "Content Creation", "Settings")
- Submodules should be specific features or tasks within a module
- Descriptions should be clear, concise, and based ONLY on the provided content
- Group similar topics together - avoid creating duplicate modules for similar concepts
- Use the actual terminology from the documentation when possible

Documentation Content:
{content}

Return a JSON array where each object has:
- "module": string (module name)
- "Description": string (detailed description)
- "Submodules": object (key-value pairs: submodule_name -> description)

Format your response as valid JSON only, no additional text.
"""
        
        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that extracts structured information from documentation. Always return valid JSON array."},
                        {"role": "user", "content": prompt + "\n\nReturn a JSON array directly, not wrapped in an object."}
                    ],
                    temperature=0.3
                )
                result_text = response.choices[0].message.content
            else:  # anthropic
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=4096,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                result_text = response.content[0].text
            
            # Try to parse JSON from response
            # Sometimes the response might have markdown code blocks
            result_text = result_text.strip()
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.startswith("```"):
                result_text = result_text[3:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            result_text = result_text.strip()
            
            # Try to extract JSON array
            try:
                parsed = json.loads(result_text)
                # If it's a dict with a key, try to get the array
                if isinstance(parsed, dict):
                    # Look for common keys
                    for key in ['modules', 'result', 'data', 'output']:
                        if key in parsed and isinstance(parsed[key], list):
                            return parsed[key]
                    # If no key found, try to convert dict to list
                    if len(parsed) == 1:
                        return [list(parsed.values())[0]]
                elif isinstance(parsed, list):
                    return parsed
            except json.JSONDecodeError:
                # Try to find JSON array in the text
                import re
                json_match = re.search(r'\[.*\]', result_text, re.DOTALL)
                if json_match:
                    parsed = json.loads(json_match.group())
                    return parsed if isinstance(parsed, list) else [parsed]
            
            logger.error("Failed to parse JSON from AI response")
            return []
        
        except Exception as e:
            logger.error(f"Error in AI extraction: {e}")
            return []
    
    def deduplicate_modules(self, modules: List[Dict]) -> List[Dict]:
        """
        Deduplicate similar modules and submodules.
        Uses semantic similarity to merge similar topics.
        """
        if not modules:
            return modules
        
        # Simple deduplication based on module names
        seen_modules = {}
        deduplicated = []
        
        for module in modules:
            module_name = module.get('module', '').lower().strip()
            
            # Check for similar module names
            is_duplicate = False
            for seen_name in seen_modules.keys():
                # Simple similarity check
                if self._are_similar(module_name, seen_name):
                    # Merge submodules
                    existing = seen_modules[seen_name]
                    existing['Submodules'].update(module.get('Submodules', {}))
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                seen_modules[module_name] = module
                deduplicated.append(module)
        
        return deduplicated
    
    def _are_similar(self, name1: str, name2: str) -> bool:
        """Check if two module names are similar."""
        # Simple similarity check - can be enhanced with embeddings
        name1_words = set(name1.split())
        name2_words = set(name2.split())
        
        # If more than 50% words overlap, consider similar
        if not name1_words or not name2_words:
            return False
        
        overlap = len(name1_words & name2_words) / max(len(name1_words), len(name2_words))
        return overlap > 0.5

