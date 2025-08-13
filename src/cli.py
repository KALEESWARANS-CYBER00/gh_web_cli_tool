#!/usr/bin/env python3
import argparse
from auth import save_token
from github_api import run_gh_command

def cmd_login():
    token = input("Paste your GitHub token from the webpage login: ").strip()
    save_token(token)
    print("✅ Token saved!")

def cmd_list_repos():
    output = run_gh_command(["repo", "list", "--limit", "5"])
    print(output)

def main():
    parser = argparse.ArgumentParser(description="Cross-platform GitHub CLI Tool with Web Login")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("login", help="Login with token from webpage")
    subparsers.add_parser("list-repos", help="List your repositories")

    args = parser.parse_args()

    if args.command == "login":
        cmd_login()
    elif args.command == "list-repos":
        cmd_list_repos()

if __name__ == "__main__":
    main()
