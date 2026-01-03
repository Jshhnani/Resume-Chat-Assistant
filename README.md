# Resume Chatbot 🤖

An intelligent, system-prompt-driven resume chatbot that provides factual, accurate responses to HR questions about a candidate's professional profile—without document retrieval or hallucinations.

## 🎯 Features

- **100% Factual Responses**: Only answers from embedded profile data
- **No Hallucinations**: Strict constraints prevent fabricated information
- **Fast & Simple**: No vector databases or retrieval systems needed
- **Easy Customization**: Just update the JSON profile with your data
- **Conversational Memory**: Maintains context within a session
- **Professional Tone**: HR-ready responses

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up API Key

**Option A: Environment Variable**
```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Option B: .env File**
```bash
cp .env.example .env
# Edit .env and add your API key
```

If using .env, install python-dotenv and modify the script to load it:
```python
from dotenv import load_dotenv
load_dotenv()
```

### 3. Customize Your Profile

Edit `profile_data.json` with your actual resume information:

```json
{
  "personal_info": {
    "name": "Your Name",
    "title": "Your Job Title",
    "email": "your.email@example.com",
    ...
  },
  "experience": [...],
  "education": [...],
  ...
}
```

### 4. Run the Chatbot

```bash
python resume_chatbot.py
```

## 💬 Example Conversation

```
HR: What programming languages does John know?
Assistant: John knows Python, JavaScript, TypeScript, SQL, and Bash.

HR: Tell me about their current role.
Assistant: John is currently a Senior Software Engineer at TechCorp Inc. in San Francisco, working there since January 2022. They lead development of microservices architecture serving 2M+ users and mentor a team of 4 junior engineers.

HR: What about AWS experience?
Assistant: John has hands-on AWS experience, including EC2, S3, Lambda, and RDS. They also hold an AWS Certified Solutions Architect - Associate certification from October 2023.
```

## 🔧 Customization Options

### Change LLM Model

In `resume_chatbot.py`, modify the model parameter:

```python
model="gpt-4o"  # Better quality, higher cost
model="gpt-4o-mini"  # Cost-effective (default)
```

### Use Anthropic Claude

Replace OpenAI with Anthropic:

```python
from anthropic import Anthropic
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
```

### Adjust Response Style

Modify system prompt temperature and max_tokens in the `chat()` method.

## 📁 File Structure

```
RJ/
├── resume_chatbot.py      # Main chatbot script
├── profile_data.json      # Your resume data (CUSTOMIZE THIS)
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variable template
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🎓 How It Works

1. **Profile Embedding**: Your entire resume is embedded in the system prompt as JSON
2. **Strict Constraints**: LLM is instructed to ONLY use profile data, never fabricate
3. **Temperature=0**: Ensures consistent, deterministic responses
4. **Conversation Memory**: Maintains context across questions in a session
5. **Graceful Degradation**: Admits when information isn't available

## 💡 Tips for Best Results

- **Be Detailed**: Add comprehensive info to your profile JSON
- **Include Metrics**: Numbers make responses more impressive ("2M+ users", "40% improvement")
- **Use Proper Dates**: Helps answer "how long" questions accurately
- **List Technologies**: Be specific about tools, frameworks, versions
- **Add Projects**: Great for showing hands-on experience

## 🚨 Limitations

- **Static Profile**: Requires manual JSON updates (no auto-sync with LinkedIn/etc)
- **API Costs**: Each query costs tokens (~$0.0001-0.001 per question with gpt-4o-mini)
- **No Authentication**: Anyone with access can query (add auth if deploying publicly)
- **English Only**: Default profile is English (but LLM can respond in other languages)

## 🔒 Security Notes

- Never commit `.env` with real API keys
- Don't include sensitive info (SSN, passwords) in profile
- If deploying publicly, add rate limiting and authentication
- Consider using environment-specific API keys

## 📝 License

Free to use and modify for personal or commercial projects.

## 🤝 Contributing

Feel free to customize and extend! Possible enhancements:
- Web interface (Gradio/Streamlit)
- Multi-language support
- Voice interaction
- Integration with LinkedIn API
- Analytics dashboard

---

**Ready to impress HR? Start customizing your profile now!** 🚀