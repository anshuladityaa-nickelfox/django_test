#!/bin/bash
# Setup git hooks for this project
# Run this after cloning the repository

echo "Setting up git hooks..."
git config core.hooksPath .githooks

if [ $? -eq 0 ]; then
    echo "✅ Git hooks configured successfully!"
    echo "Hooks are now active in .githooks/"
else
    echo "❌ Failed to configure git hooks"
    exit 1
fi
