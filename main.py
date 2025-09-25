#!/usr/bin/env python3
"""
Minimal CLI for GitHub Public API - Repository Search

Instructions:
  If user asks for information about GitHub repositories:
   - Use the github_search tool to search public repositories by topics, keywords, stars, etc.
   - Save the information to a file
   - Parse it to get repository information you need.

Usage:
  python github_search/main.py --q "machine learning python" --count 10 --sort stars --order desc --table
  python github_search/main.py --q "topic:react language:javascript" --count 5 --json
  python github_search/main.py --q "stars:>1000 language:python" --count 20 --sort updated

Env:
  GITHUB_API_TOKEN must be set (optional but recommended for higher rate limits)

Docs:
  Endpoint: https://api.github.com/search/repositories
  Auth header: Authorization: token <API_TOKEN> (optional)
  Rate limits: 60/hour without auth, 5000/hour with auth

Setup:
  python3 -m venv venv
  source venv/bin/activate
  pip install requests
"""

import argparse
import os
import sys
import json
import textwrap
from typing import Any, Dict, List, Optional
import requests

API_URL = "https://api.github.com/search/repositories"

def parse_args():
    p = argparse.ArgumentParser(description="CLI for GitHub Repository Search API")
    p.add_argument("--q", required=True, help="Search query (supports GitHub search syntax)")
    p.add_argument("--count", type=int, default=10, help="Number of results per page, default 10, max 100")
    p.add_argument("--page", type=int, default=1, help="Page number, default 1")
    p.add_argument("--sort", choices=["stars", "forks", "help-wanted-issues", "updated"],
                   help="Sort by stars, forks, help-wanted-issues, or updated")
    p.add_argument("--order", choices=["asc", "desc"], default="desc",
                   help="Sort order: asc or desc, default desc")
    p.add_argument("--json", action="store_true", help="Print full JSON response")
    p.add_argument("--table", action="store_true", help="Pretty print a compact table of results")
    p.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout seconds")
    p.add_argument("--save", help="Optional path to save raw JSON response")
    return p.parse_args()

def build_params(args) -> Dict[str, Any]:
    params = {
        "q": args.q,
        "per_page": min(args.count, 100),  # GitHub API max is 100
        "page": args.page,
        "order": args.order,
    }
    if args.sort:
        params["sort"] = args.sort
    return params

def format_number(num: int) -> str:
    """Format large numbers with k/M suffixes"""
    if num >= 1000000:
        return f"{num/1000000:.1f}M"
    elif num >= 1000:
        return f"{num/1000:.1f}k"
    else:
        return str(num)

def compact_table(repositories: List[Dict[str, Any]]) -> str:
    lines = []
    for i, repo in enumerate(repositories, start=1):
        name = repo.get("full_name", "")
        url = repo.get("html_url", "")
        description = repo.get("description", "No description") or "No description"
        stars = format_number(repo.get("stargazers_count", 0))
        forks = format_number(repo.get("forks_count", 0))
        language = repo.get("language", "N/A") or "N/A"
        updated = repo.get("updated_at", "").split("T")[0] if repo.get("updated_at") else "N/A"

        # Truncate description if too long
        if len(description) > 120:
            description = description[:117] + "..."

        wrapped_desc = textwrap.fill(description, width=88, initial_indent="    ", subsequent_indent="    ")

        lines.append(f"{i:>2}. {name} ⭐{stars} 🍴{forks} [{language}]")
        lines.append(f"    {url}")
        lines.append(f"{wrapped_desc}")
        lines.append(f"    Updated: {updated}")
        if i < len(repositories):  # Add separator except for last item
            lines.append("")

    return "\n".join(lines)

def extract_repositories(resp_json: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Extract repository items from GitHub API response"""
    return resp_json.get("items", [])

def main():
    api_token = os.getenv("GITHUB_API_TOKEN")

    args = parse_args()
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "github-search-cli/1.0"
    }

    if api_token:
        headers["Authorization"] = f"token {api_token}"

    params = build_params(args)

    try:
        r = requests.get(API_URL, headers=headers, params=params, timeout=args.timeout)
        r.raise_for_status()
        data = r.json()
    except requests.HTTPError as e:
        error_msg = f"HTTP error: {e}"
        if hasattr(e, 'response') and e.response:
            try:
                error_data = e.response.json()
                if 'message' in error_data:
                    error_msg += f" - {error_data['message']}"
            except:
                error_msg += f" - {e.response.text}"
        print(error_msg, file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"Request failed: {e}", file=sys.stderr)
        sys.exit(3)

    if args.save:
        with open(args.save, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    if args.json or not args.table:
        # default to JSON so callers can pipe and parse
        print(json.dumps(data, ensure_ascii=False, indent=2))
        if args.table:
            print("\n---\n")

    if args.table:
        repositories = extract_repositories(data)
        total_count = data.get("total_count", 0)
        if not repositories:
            print("No repositories found")
            return

        print(f"Found {total_count:,} repositories (showing {len(repositories)})")
        print("=" * 80)
        print(compact_table(repositories))

if __name__ == "__main__":
    main()