# LLM PR Reviewer Action

A GitHub Action that automatically reviews Pull Requests using Groq's high-performance **Llama-3.3-70b-versatile** model.

## Features

- **Automated PR Reviews**: Automatically runs when a pull request is opened or synchronized.
- **Powered by Groq & Llama-3**: Leverages the blazing fast Groq API and the powerful Llama-3.3-70b model to analyze code diffs.
- **Actionable Feedback**: Posts a concise, constructive review directly to the PR as a comment, covering potential bugs, performance issues, security vulnerabilities, and code maintainability.

## Setup

### 1. Configure Secrets

You need to provide a Groq API Key for the action to work.
1. Go to your repository **Settings** > **Secrets and variables** > **Actions**.
2. Click **New repository secret**.
3. Name it `GROQ_API_KEY` and paste your API key from Groq.

### 2. Configure Workflow Permissions

Ensure that GitHub Actions has permission to write comments to your PRs.
1. Go to your repository **Settings** > **Actions** > **General**.
2. Scroll down to **Workflow permissions**.
3. Select **Read and write permissions** and save.

### 3. Create a Workflow File

Create a new workflow file in your repository (e.g., `.github/workflows/pr-review.yml`) with the following content:

```yaml
name: Auto PR Review

on:
  pull_request:
    types: [opened, synchronize]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      # Uses the action defined in this repository
      - name: Run LLM PR Reviewer
        uses: ./ 
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          groq_api_key: ${{ secrets.GROQ_API_KEY }}
```

## Inputs

| Input Name | Required | Description |
|---|---|---|
| `github_token` | Yes | The automatically generated generic GitHub token (`${{ secrets.GITHUB_TOKEN }}`). Used to fetch diffs and post comments. |
| `groq_api_key` | Yes | Your secret Groq API Key. |

## Development

If you'd like to modify or build this action yourself:

1. Install dependencies:
   ```bash
   npm install
   ```

2. To build the action (compiles `index.js` into the `dist` folder):
   ```bash
   npm run build
   ```

Make sure that `dist/index.js` is committed to the repository, as GitHub Actions requires the bundled script to run.
