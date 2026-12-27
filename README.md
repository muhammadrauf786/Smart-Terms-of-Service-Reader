# Smart Terms of Service Reader: Gotcha Sketch, Honest Limits

A small Python sketch that downloads a terms or privacy page, strips scripts, styles, navigation, header and footer, cuts the text into roughly 8,000 character chunks, and asks a language model for plain English bullets flagging arbitration, data sharing, no-refund policies, auto-renewal and class action waivers.

Write-up with honest limits: https://muhammadrauf.com/smart-terms-of-service-reader-gotchas/

## Honest scope

- Credit: five concrete hostile categories in the prompt, temperature 0.1, script style navigation header footer stripping, timeout set, non-200 and network failure exit with an error instead of an empty audit, verified.
- It never checks the page is the terms. A login page and PDF bytes were chunked and analysed as a contract, verified. Cookie banner text survives, header and footer legal lines are deleted, verified. No content type, size, JavaScript rendering, redirect or document identity check. A private local address was accepted, verified, so do not run this as a public fetch service.
- Chunks cut clauses, not sections. Lines pack to 8,000 characters, headings flatten, definitions sever, no overlap, no synthesis, duplicates and contradictions unreconciled. One 20,000 character line became one oversized chunk, verified.
- Five categories only. Liability, indemnity, termination, content licence and AI training, unilateral changes, governing law, retention, deletion and arbitration opt out deadlines are never requested. No severity grade, overall verdict or jurisdiction.
- No quoted evidence. The prompt never demands the sentence behind a flag, verified in the captured prompt, so bullets cannot be checked against the original. Chunk text is unfenced, an invented red flag with script markup was accepted verbatim, verified.
- Missing key and provider failure still write a report and announce audit complete, verified, with no failure count or nonzero exit. Reply cap 600 tokens, truncation unchecked.
- Output folder is not created, verified crash after model calls, existing reports overwrite silently, no provenance, fetch date, source hash or diffing. Markdown only. README and licence were empty, MIT added. The single test file does not compile as committed, verified, and only covers an invalid address.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Terms-of-Service-Reader.git
cd Smart-Terms-of-Service-Reader
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.legal_parser https://example.com/terms --output tos_summary.md
```

Run it as a module as shown. General information only, not legal advice. Always check flagged clauses in the original document.

## Testing

Syntax checks passed on both source files on 28 December 2026, the test file fails to compile as committed. Scraper and parser executed directly with stubbed dependencies covering normal page, header footer removal, login page, PDF bytes, 404, network failure, private address, oversized line chunk, missing key, provider failure, invented reply verbatim and missing output folder crash. Existing test suite not run, pytest and runtime libraries are not installed. No live download or model call made.

## Build order

1. Document identity checks, content type, effective date, honest refusal for login walls, shells and PDFs.
2. Heading aware splitting with section paths, definition carry over and overlap.
3. Wider categories including liability, termination, content licence, changes, retention and opt out deadlines.
4. Verbatim quote behind every flag, validated against the chunk, document text fenced.
5. Synthesis pass with deduplication, severity, overall verdict and jurisdiction.
6. Honest failure counts, key checked first, provenance and diffing, fixed tests with fixtures.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
