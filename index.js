import * as core from '@actions/core';
import * as github from '@actions/github';
import Groq from 'groq-sdk';

async function run() {
  try {
    const githubToken = core.getInput('github_token');
    const groqApiKey = core.getInput('groq_api_key');

    if (!githubToken) throw new Error("Missing 'github_token' input");
    if (!groqApiKey) throw new Error("Missing 'groq_api_key' input");

    const octokit = github.getOctokit(githubToken);
    const { context } = github;

    if (context.eventName !== 'pull_request' && context.eventName !== 'pull_request_target') {
      core.warning('This action only runs on pull requests.');
      return;
    }

    const prNumber = context.payload.pull_request.number;
    const owner = context.repo.owner;
    const repo = context.repo.repo;

    // Fetch the PR diff
    const { data: pullRequest } = await octokit.rest.pulls.get({
      owner,
      repo,
      pull_number: prNumber,
      mediaType: {
        format: 'diff'
      }
    });

    const diff = typeof pullRequest === 'string' ? pullRequest : JSON.stringify(pullRequest);
    if (!diff || diff.length === 0) {
      core.info('No diff found for this PR.');
      return;
    }

    const groq = new Groq({ apiKey: groqApiKey });

    // Construct prompt
    const prompt = `You are an expert software engineer reviewing a GitHub Pull Request.
Below is the unified diff of the changes. Please review the code for:
- Logic errors or bugs
- Performance issues
- Security vulnerabilities
- Readability and maintainability
- Suggest improvements where appropriate

Provide a concise, constructive review. Format your response in Markdown.

Diff:
\`\`\`diff
${diff}
\`\`\``;

    core.info('Sending PR diff to Groq for analysis...');

    const chatCompletion = await groq.chat.completions.create({
      messages: [
        {
          role: 'system',
          content: 'You are a thorough and helpful expert code reviewer.'
        },
        {
          role: 'user',
          content: prompt
        }
      ],
      model: 'llama-3.3-70b-versatile',
      temperature: 0.1,
      max_tokens: 2048,
    });

    const reviewComment = chatCompletion.choices[0]?.message?.content || 'No review generated.';

    // Post review comment to PR
    core.info('Posting review to GitHub PR...');
    await octokit.rest.issues.createComment({
      owner,
      repo,
      issue_number: prNumber,
      body: `### 🤖 Groq Llama-3 PR Review\n\n${reviewComment}`
    });

    core.info('Review posted successfully.');
  } catch (error) {
    core.setFailed(error.message);
  }
}

run();
