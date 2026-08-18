"""
This project will scan github repos and get a project description to put in curriculum vitae.
"""

import github_parser
import ai_analyzer
from dotenv import load_dotenv
import argparse
load_dotenv()

def main(repo_url: str, style: str, output_file: str):
    gp = github_parser.GitHubParser()
    try:
        repo_data = gp.get_repo_data(repo_url)
    except Exception as e:
        print(f"Errore durante il recupero dei dati: {e}")
        return
    if "error" in repo_data:
        print(repo_data["error"])
        return

    analyzer = ai_analyzer.AIanalyzer()
    cv_points = analyzer.generate_cv_description(repo_data, style=style)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(cv_points)
        print(f"Descrizione scritta con successo in {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analizza una repository GitHub e genera 3 punti chiave per CV o LinkedIn."
    )
    parser.add_argument("repo_url", help="URL della repository GitHub (es. https://github.com/user/repo)")
    parser.add_argument(
        "--style",
        choices=["standard", "linkedin"],
        default="standard",
        help="Stile della descrizione (default: standard = CV)",
    )
    parser.add_argument(
        "--linkedin",
        action="store_true",
        help="Scorciatoia per --style linkedin",
    )
    parser.add_argument(
        "-o", "--output",
        default="output.txt",
        help="File di output (default: output.txt)",
    )
    args = parser.parse_args()

    style = "linkedin" if args.linkedin else args.style
    main(repo_url=args.repo_url, style=style, output_file=args.output)
