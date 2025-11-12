# Deep Research

AI research assistant that searches the web, analyzes sources, and extracts actionable insights.

## What it does

Takes a research query and generates a comprehensive report with:
- Web search across multiple sources
- Source credibility analysis
- Actionable recommendations
- Risk assessment
- Follow-up research capabilities

## Install

### Using UV (recommended)

```bash
# Install UV if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv pip install -r requirements.txt

# Or sync from pyproject.toml
uv sync
```

### Using pip

```bash
pip install -r requirements.txt
```

Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

## Usage

### Test your setup first

```bash
uv run python test_setup.py
```

### Run the application

```bash
# With UV (recommended)
uv run python deep_research.py

# Or with Makefile
make run

# Or with regular Python
python deep_research.py
```

### How to use

1. Enter a research query (e.g., "marketing strategies for small businesses")
2. Enable/disable enhancements (source credibility, action items)
3. Click "Run Research"
4. **Watch the Status tab** for real-time progress updates
5. **Check the Results tab** for the final comprehensive report

The research takes 2-5 minutes. You'll see progress in the Status tab while it searches and analyzes.

### Quick Start with Makefile

```bash
make install  # Install dependencies
make run      # Run the application
make clean    # Clean up cache files
```

## Features

### Core
- Parallel web searches (5 concurrent)
- AI-powered synthesis
- Real-time progress tracking
- Markdown reports

### Enhanced (optional)
- Query clarification
- Source credibility scoring (1-10 scale)
- Action item extraction
- Risk and opportunity analysis
- Multiple output formats

## Cost

Typical query costs $0.01-0.03 using OpenAI's API (about a penny per report).

## Example queries

- "Future of electric vehicles in 2025"
- "Best marketing strategies for small businesses"
- "Benefits of remote work for companies"

## Requirements

- Python 3.12+
- OpenAI API key
- Internet connection
