#!/bin/bash

# # Project root folder
# PROJECT_NAME="agent-job-assistant"

# echo "Creating project structure..."

# # Create root directory
# mkdir -p $PROJECT_NAME

# # Navigate into project
# cd $PROJECT_NAME

# Create folders
mkdir -p config
mkdir -p agent
mkdir -p tools
mkdir -p prompts
mkdir -p data

# Create files

# Root
touch main.py

# Config
touch config/settings.py

# Agent modules
touch agent/controller.py
touch agent/planner.py
touch agent/evaluator.py
touch agent/memory.py

# Tools
touch tools/job_search.py
touch tools/resume_parser.py
touch tools/skill_extractor.py
touch tools/matcher.py
touch tools/generator.py

# Prompts
touch prompts/planner_prompt.txt
touch prompts/evaluator_prompt.txt
touch prompts/generator_prompt.txt

# Data
touch data/resume.txt
touch data/memory.json

echo "Project structure created successfully!"

# Show structure
echo ""
echo "Generated structure:"
find . -print