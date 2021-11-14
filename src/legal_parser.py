"""
Day 052 - Smart Terms of Service Reader
src/legal_parser.py

Sends chunked legal text to OpenAI, identifying gotchas and writing summaries.
CLI entry point.
"""

import os
import sys
from pathlib import Path
import click
import openai
from dotenv import load_dotenv

from .tos_scraper import fetch_and_chunk_tos

load_dotenv()

def evaluate_tos_chunk(chunk_text: str) -> str:
    """Queries OpenAI to analyze the legal text chunk for privacy gotchas."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return "- [Warning] OPENAI_API_KEY not configured. Failed to analyze."
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a Consumer Rights Legal Assistant. Analyze the provided ToS/Privacy policy document chunk.\n"
        "1. Identify user-hostile clauses (Arbitration, Data sharing, No-refund policies, Auto-renewal, Class action waivers).\n"
        "2. Translate complex legalese into simplified plain English bullet points.\n"
        "3. Mark critical issues in bold RED caps e.g. [CRITICAL GOTCHA] or [RED FLAG].\n"
        "Return ONLY the plain English Markdown summary bullet list."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": chunk_text}
            ],
            temperature=0.1,
            max_tokens=600
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ OpenAI ToS analysis failed: {e}")
        return "- Failed to analyze chunk."

@click.command()
@click.argument("url")
@click.option("--output", "-o", type=click.Path(), default="tos_summary.md", help="Output Markdown report path.")
def main(url, output):
    """Smart Terms of Service Reader - Scrapes and translates legalese to reveal gotchas."""
    click.echo("🕷️ Downloading and chunking ToS document...")
    chunks = fetch_and_chunk_tos(url)
    
    if not chunks:
        click.secho("❌ Failed to retrieve or parse document.", fg="red")
        sys.exit(1)
        
    click.echo(f"🧠 Analyzing {len(chunks)} chunks using AI. This may take a moment...")
    
    summaries = []
    summaries.append(f"# ToS TL;DR & Gotchas Audit for {url}\n")
    
    for idx, chunk in enumerate(chunks, 1):
        click.echo(f"   Analyzing chunk {idx}/{len(chunks)}...")
        summary = evaluate_tos_chunk(chunk)
        summaries.append(f"## Section #{idx} Audit")
        summaries.append(summary + "\n")
        
    out_path = Path(output)
    out_path.write_text("\n".join(summaries), encoding="utf-8")
    
    click.echo("\n" + "="*50)
    click.echo("\n".join(summaries[:6]))
    click.echo("...")
    click.echo("="*50)
    click.secho(f"\n🎉 Audit complete! Summary report saved to: {out_path}", fg="green", bold=True)

if __name__ == "__main__":
    main()
