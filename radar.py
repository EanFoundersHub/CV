name: Daily Impact Career Radar

on:
  workflow_dispatch:
  schedule:
    # 12:00 UTC = 7:00 a.m. Colombia time (UTC-5)
    - cron: "0 12 * * *"

permissions:
  contents: read
  issues: write

jobs:
  run-radar:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run radar
        run: python run.py

      - name: Upload digest artifact
        uses: actions/upload-artifact@v4
        with:
          name: impact-career-radar-digest
          path: output/

      - name: Create GitHub issue with digest
        if: always()
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const path = 'output/digest.md';
            if (!fs.existsSync(path)) {
              core.warning('No digest found.');
              return;
            }
            const body = fs.readFileSync(path, 'utf8');
            const today = new Date().toISOString().slice(0, 10);
            await github.rest.issues.create({
              owner: context.repo.owner,
              repo: context.repo.repo,
              title: `Impact Career Radar - ${today}`,
              body
            });
