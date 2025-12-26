# How to Get Free API Keys

## Option 1: OpenAI API (Recommended for Testing)

### Steps to Get OpenAI API Key:

1. **Sign up at OpenAI**
   - Go to: https://platform.openai.com/signup
   - Create an account (you can use Google/Microsoft login)

2. **Add Payment Method** (Required)
   - OpenAI requires a payment method on file
   - However, you get **$5 in free credits** when you first add a payment method
   - This is usually enough for testing and small projects

3. **Create API Key**
   - Go to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Copy the key (starts with `sk-proj-` or `sk-`)
   - **Important**: Save it immediately - you won't see it again!

4. **Set Usage Limits** (Optional but Recommended)
   - Go to: https://platform.openai.com/account/billing/limits
   - Set a monthly spending limit to avoid unexpected charges
   - For testing, $5-10 limit is usually safe

### Cost Estimate:
- GPT-4 Turbo: ~$0.01 per 1K tokens (input), ~$0.03 per 1K tokens (output)
- GPT-3.5 Turbo: ~$0.0005 per 1K tokens (much cheaper)
- **$5 free credit** = ~500K tokens with GPT-3.5 (plenty for testing!)

---

## Option 2: Anthropic Claude API

### Steps to Get Anthropic API Key:

1. **Sign up at Anthropic**
   - Go to: https://console.anthropic.com/signup
   - Create an account

2. **Check for Free Credits**
   - Anthropic sometimes offers free credits to new users
   - Check your account dashboard after signup

3. **Create API Key**
   - Go to: https://console.anthropic.com/settings/keys
   - Click "Create Key"
   - Copy the key (starts with `sk-ant-`)

### Cost Estimate:
- Claude Opus: ~$0.015 per 1K tokens
- Claude Sonnet: ~$0.003 per 1K tokens (cheaper option)

---

## Option 3: Free Alternatives (No API Key Needed)

### Using Free Local Models (Advanced)

If you want to avoid API costs entirely, you can use free local models:

1. **Ollama** (Easiest)
   ```bash
   # Install Ollama from https://ollama.ai
   # Then run:
   ollama pull llama2
   ```

2. **Hugging Face Transformers** (Free, but requires GPU for good performance)

### Using Free Tier Services:

1. **Hugging Face Inference API**
   - Free tier available
   - Limited requests per month
   - Sign up at: https://huggingface.co/

2. **Google Colab**
   - Free GPU access
   - Can run models locally
   - No API key needed

---

## Option 4: Use Free Credits from Cloud Providers

### Microsoft Azure OpenAI
- New Azure accounts get $200 free credits
- Includes access to OpenAI models
- Sign up at: https://azure.microsoft.com/free/

### Google Cloud
- New accounts get $300 free credits
- Can use Vertex AI (includes Claude and other models)
- Sign up at: https://cloud.google.com/free

---

## Quick Setup Guide

### For OpenAI (Easiest):

1. Go to: https://platform.openai.com/signup
2. Sign up and verify email
3. Add payment method (get $5 free credit)
4. Go to: https://platform.openai.com/api-keys
5. Create API key
6. Add to your `.env` file:
   ```
   OPENAI_API_KEY=sk-proj-your-key-here
   ```

### For Anthropic:

1. Go to: https://console.anthropic.com/signup
2. Sign up and verify email
3. Go to: https://console.anthropic.com/settings/keys
4. Create API key
5. Add to your `.env` file:
   ```
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   ```

---

## Cost-Saving Tips

1. **Use GPT-3.5 instead of GPT-4** for testing
   - Much cheaper (~20x difference)
   - Still very capable for this task
   - Modify `ai_agent.py` to use `gpt-3.5-turbo` instead of `gpt-4-turbo-preview`

2. **Set Usage Limits**
   - Always set spending limits
   - Monitor usage in dashboard

3. **Cache Results**
   - Don't re-process the same URLs
   - Save outputs to avoid duplicate API calls

4. **Limit Pages Crawled**
   - Use lower `max-pages` for testing
   - Process smaller documentation sites first

---

## Recommended for Testing

**Best Option**: OpenAI with GPT-3.5 Turbo
- Easy to set up
- $5 free credit
- Very cheap (~$0.0005 per 1K tokens)
- $5 = ~10 million tokens with GPT-3.5!

---

## Important Notes

⚠️ **Never share your API keys publicly**
- Don't commit `.env` file to Git (it's in `.gitignore`)
- Don't share keys in screenshots or videos
- If exposed, revoke and create a new key immediately

⚠️ **Monitor Usage**
- Check your usage dashboard regularly
- Set up billing alerts
- Use spending limits

---

## Need Help?

If you encounter issues:
1. Check the API provider's status page
2. Verify your API key is correct
3. Check your account has credits/balance
4. Review error messages in the Streamlit app

