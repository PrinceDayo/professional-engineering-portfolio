# Quality checks
Run `python quality/check_portfolio.py` from a local checkout. The checker validates simple relative Markdown links and sample CSV column counts; it is not a security scanner or a comprehensive Markdown parser.

PowerShell tests require Pester 5. Run `Invoke-Pester ./powershell-automation/tests` in an authorized development environment. No cloud credentials are required.

Before release, review code, test results, claims and publication rights. Infrastructure examples require separate compilation and validation.
