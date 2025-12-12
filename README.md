# KFF.org Chatbot

A chatbot that answers questions using **only** information sourced from KFF.org (Kaiser Family Foundation). Every sentence in the chatbot's responses is tied back to specific KFF.org sources with proper citations.

## Features

- **KFF.org-only responses**: All information comes exclusively from KFF.org articles and reports
- **Citation tracking**: Every sentence includes citation markers ([1], [2], etc.)
- **Source verification**: Full list of sources with URLs provided with each response
- **Health policy expertise**: Leverages KFF's comprehensive health policy and data coverage

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

## Usage

### Web Interface (Deployed on Render)

Access the chatbot through a web browser at your Render deployment URL. Simply type your questions into the chat interface.

### Command Line Interface

Run the interactive chatbot locally:
```bash
python main.py
```

Then ask questions about health policy, healthcare data, Medicare, Medicaid, ACA, and other topics covered by KFF.org.

### Python API

You can also use the chatbot in your own Python code:

```python
from chatbot import KFFChatbot

# Initialize the chatbot
bot = KFFChatbot()

# Ask a question
response = bot.chat("What are the latest trends in health insurance coverage?")
print(response)
```

## Deployment

This project is configured for easy deployment on Render:

1. Push the repository to GitHub
2. Connect your GitHub repository to Render
3. Render will automatically detect the `render.yaml` configuration
4. Add your `ANTHROPIC_API_KEY` as an environment variable in Render
5. Deploy and access your chatbot via the provided URL

## How It Works

1. **Search**: When you ask a question, the chatbot searches KFF.org for relevant articles
2. **Fetch**: It retrieves the full content of the top matching articles
3. **Analyze**: Claude AI analyzes the content to answer your question
4. **Cite**: Each sentence in the response is linked to specific source(s)
5. **Verify**: Sources are listed at the end with full URLs for verification

## Example

**Question**: "What is Medicare?"

**Response**:
Medicare is a federal health insurance program for people 65 and older and some younger people with disabilities [1]. The program is divided into different parts that cover specific services [1]. Part A covers hospital stays, skilled nursing facility care, hospice care, and some home health care [1]. Part B covers doctor visits, outpatient care, preventive services, and medical supplies [1].

**Sources**:
[1] Medicare Explained (November 15, 2024)
    https://www.kff.org/medicare/...

## Requirements

- Python 3.7+
- Anthropic API key (for Claude AI)
- Internet connection (to fetch KFF.org content)

## Dependencies

- `anthropic`: Claude AI API client
- `requests`: HTTP library for fetching web content
- `beautifulsoup4`: HTML parsing for extracting article content

## Project Structure

```
kff_chatbot/
├── main.py                 # Command-line interface
├── chatbot.py              # Main chatbot logic
├── kff_searcher.py         # KFF.org search and content fetching
├── citation_manager.py     # Citation tracking and management
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Limitations

- **Source availability**: Can only answer questions about topics covered on KFF.org
- **Recency**: Limited to content currently available on KFF.org
- **Interpretation**: Provides information as stated in sources; does not make inferences beyond what's explicitly written
- **Rate limiting**: Includes respectful delays between requests to KFF.org

## API Key

This chatbot requires an Anthropic API key to use Claude AI for analyzing KFF content and generating responses. You can:

1. Set the `ANTHROPIC_API_KEY` environment variable
2. Pass the API key directly when initializing the chatbot:
   ```python
   bot = KFFChatbot(api_key="your-key-here")
   ```

Get your API key at: https://console.anthropic.com/

## License

This is an educational project. Please respect KFF.org's terms of service and use this tool responsibly.

## Ethical Use

This chatbot is designed to:
- Provide accurate, sourced information about health policy
- Make health policy research more accessible
- Properly attribute all information to KFF.org

Please:
- Verify important information by checking the cited sources
- Respect KFF.org's bandwidth with reasonable usage
- Credit KFF.org when sharing information learned through this tool

## Contributing

This is a demonstration project showing how to build a citation-based chatbot. Feel free to adapt it for other knowledge bases or improve the citation tracking mechanisms.
