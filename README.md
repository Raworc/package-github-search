# GitHub Repository Search Tool

A command-line tool for searching GitHub's public repositories using the GitHub API. Search by topics, keywords, stars, language, and more with both human-readable table output and machine-readable JSON.

## Features

- **Advanced Search**: Use GitHub's powerful search syntax to find repositories
- **Multiple Output Formats**: Clean table view or full JSON response
- **Rich Repository Data**: Stars, forks, language, description, last updated
- **Sorting Options**: Sort by stars, forks, issues, or update date
- **Rate Limit Friendly**: Supports API tokens for higher limits
- **Pagination**: Control results with page size and offset

## Quick Start

1. **Setup Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Optional - Set API Token** (recommended for higher rate limits):
   ```bash
   export GITHUB_API_TOKEN=your_token_here
   ```

3. **Search Repositories**:
   ```bash
   # Search ML repos with >5000 stars
   ./venv/bin/python main.py --q "topic:machine-learning stars:>5000" --count 5 --table

   # Search React repos, get JSON output
   ./venv/bin/python main.py --q "language:javascript react" --json
   ```

## Usage

```bash
python main.py --q "SEARCH_QUERY" [OPTIONS]
```

### Required Arguments
- `--q QUERY`: Search query using GitHub search syntax

### Optional Arguments
- `--count N`: Number of results per page (default: 10, max: 100)
- `--page N`: Page number (default: 1)
- `--sort TYPE`: Sort by `stars`, `forks`, `help-wanted-issues`, or `updated`
- `--order ORDER`: Sort order `asc` or `desc` (default: desc)
- `--table`: Display results in a readable table format
- `--json`: Output full JSON response
- `--save PATH`: Save raw JSON response to file
- `--timeout SECONDS`: HTTP timeout (default: 15.0)

## Search Examples

### By Programming Language
```bash
# Python repositories with >1000 stars
./venv/bin/python main.py --q "language:python stars:>1000" --count 10 --sort stars

# TypeScript web frameworks
./venv/bin/python main.py --q "language:typescript topic:web-framework"
```

### By Topics
```bash
# Machine learning repositories
./venv/bin/python main.py --q "topic:machine-learning" --count 20

# Docker-related projects
./venv/bin/python main.py --q "topic:docker topic:containers"
```

### By Stars and Activity
```bash
# Highly starred repos updated recently
./venv/bin/python main.py --q "stars:>10000" --sort updated --order desc

# Popular React libraries
./venv/bin/python main.py --q "react stars:>5000 language:javascript"
```

### Complex Queries
```bash
# Python ML libraries with good documentation
./venv/bin/python main.py --q "language:python topic:machine-learning topic:documentation stars:>500"

# Recently updated web frameworks
./venv/bin/python main.py --q "topic:web-framework pushed:>2024-01-01" --sort updated
```

## GitHub Search Syntax

The tool supports GitHub's full search syntax:

| Query | Description |
|-------|-------------|
| `stars:>1000` | Repositories with more than 1000 stars |
| `language:python` | Python repositories |
| `topic:machine-learning` | Repositories tagged with machine-learning |
| `pushed:>2024-01-01` | Updated after January 1, 2024 |
| `forks:>100` | More than 100 forks |
| `size:>1000` | Repository size > 1000 KB |
| `created:2024-01-01..2024-12-31` | Created in 2024 |

## Output Formats

### Table Format (`--table`)
```
Found 167 repositories (showing 5)
================================================================================
 1. huggingface/transformers ⭐150.3k 🍴30.5k [Python]
    https://github.com/huggingface/transformers
    🤗 Transformers: State-of-the-art machine learning models...
    Updated: 2025-09-25
```

### JSON Format (`--json`)
Returns the full GitHub API response with all repository metadata including:
- Repository details (name, description, URL)
- Statistics (stars, forks, issues, size)
- Metadata (language, topics, license, dates)
- Owner information

## Authentication

While authentication is optional, it's recommended for:
- **Higher Rate Limits**: 5,000 requests/hour vs 60 requests/hour
- **Access to Private Repos**: If you have access permissions

### Creating a GitHub Token
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate a new token with `public_repo` scope
3. Set the environment variable:
   ```bash
   export GITHUB_API_TOKEN=your_token_here
   ```

## Rate Limits

- **Without Authentication**: 60 requests per hour
- **With Authentication**: 5,000 requests per hour
- **Search API Specific**: 30 requests per minute

The tool respects GitHub's rate limits automatically.

## Examples Output

### Machine Learning Libraries
```bash
./venv/bin/python main.py --q "topic:machine-learning language:python stars:>5000" --count 3 --table
```
```
Found 167 repositories (showing 3)
================================================================================
 1. huggingface/transformers ⭐150.3k 🍴30.5k [Python]
    https://github.com/huggingface/transformers
    🤗 Transformers: State-of-the-art machine learning models
    Updated: 2025-09-25

 2. scikit-learn/scikit-learn ⭐63.5k 🍴26.3k [Python]
    https://github.com/scikit-learn/scikit-learn
    scikit-learn: machine learning in Python
    Updated: 2025-09-25
```

### Web Frameworks
```bash
./venv/bin/python main.py --q "topic:web-framework stars:>10000" --count 2 --table
```
```
Found 89 repositories (showing 2)
================================================================================
 1. flutter/flutter ⭐173.1k 🍴29.3k [Dart]
    https://github.com/flutter/flutter
    Flutter makes it easy and fast to build beautiful apps
    Updated: 2025-09-25
```

## Requirements

- Python 3.7+
- `requests` library (see requirements.txt)

## Installation

```bash
git clone <repository>
cd app-github-search
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Contributing

This tool follows the same patterns as other search tools in this workspace. When adding features:

1. Maintain compatibility with existing command-line arguments
2. Follow the existing output format patterns
3. Add appropriate error handling
4. Update this README with new examples

## License

This tool is designed for educational and research purposes. Respect GitHub's API terms of service and rate limits.