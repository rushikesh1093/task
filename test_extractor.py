"""
Test script for module extractor.
Tests on sample URLs provided in the assignment.
"""

import json
import sys
from module_extractor import ModuleExtractor

# Test URLs from assignment
TEST_URLS = [
    "https://support.neo.space/hc/en-us",
    "https://wordpress.org/documentation/",
    "https://help.zluri.com/",
    "https://www.chargebee.com/docs/2.0/"
]


def test_extraction(url: str, output_file: str, provider: str = "openai", max_pages: int = 30):
    """Test extraction on a single URL."""
    print(f"\n{'='*80}")
    print(f"Testing: {url}")
    print(f"{'='*80}\n")
    
    try:
        extractor = ModuleExtractor(ai_provider=provider, max_pages=max_pages)
        modules = extractor.extract_from_urls([url])
        
        if modules:
            extractor.save_output(modules, output_file)
            print(f"✅ Success! Extracted {len(modules)} modules")
            print(f"📄 Output saved to: {output_file}")
            
            # Print summary
            total_submodules = sum(len(m.get('Submodules', {})) for m in modules)
            print(f"📊 Summary: {len(modules)} modules, {total_submodules} submodules")
            
            # Print first module as sample
            if modules:
                print(f"\n📦 Sample Module: {modules[0].get('module', 'N/A')}")
                print(f"   Description: {modules[0].get('Description', 'N/A')[:100]}...")
        else:
            print("⚠️  No modules extracted")
            return False
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


def main():
    """Run tests on all URLs."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Test module extractor on sample URLs')
    parser.add_argument('--url', help='Test single URL instead of all')
    parser.add_argument('--provider', choices=['openai', 'anthropic'], default='openai')
    parser.add_argument('--max-pages', type=int, default=30, help='Max pages per URL')
    
    args = parser.parse_args()
    
    if args.url:
        urls_to_test = [args.url]
    else:
        urls_to_test = TEST_URLS
    
    results = []
    for i, url in enumerate(urls_to_test, 1):
        output_file = f"output/test_output_{i}.json"
        success = test_extraction(url, output_file, args.provider, args.max_pages)
        results.append((url, success))
    
    # Summary
    print(f"\n{'='*80}")
    print("Test Summary")
    print(f"{'='*80}")
    for url, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {url}")
    
    passed = sum(1 for _, success in results if success)
    print(f"\nTotal: {passed}/{len(results)} tests passed")


if __name__ == "__main__":
    import os
    os.makedirs("output", exist_ok=True)
    main()

