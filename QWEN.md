# QWEN Instructions for Todo Console App

## Project Overview

This is the Phase I implementation of the "Evolution of Todo" project - a console-based todo application with in-memory storage.

## Current Status

Phase I is complete with all basic features implemented:
- Add, view, delete, update, and mark tasks as complete
- Clean menu interface with numeric and short command options
- In-memory storage (no persistence)
- Error handling and user-friendly prompts

## Next Steps

For Phase II (Full-Stack Web Application), you'll need to:
1. Create a new specification for the web interface
2. Implement a FastAPI backend with endpoints for all current functionality
3. Create a Next.js frontend with similar functionality
4. Introduce database persistence with SQLModel and Neon Serverless Postgres

## Development Guidelines

- All future development should follow the spec-driven approach
- Create detailed specifications before implementing any new features
- Use Qwen to generate code from specifications
- Maintain the same function signatures and interfaces where possible for consistency

## Files Structure

- `src/todo_app/` - Contains all the current console application code
- `specs-history/` - Directory for all feature specifications
- `pyproject.toml` - Project dependencies and metadata
- `.specify/memory/constitution.md` - Project constitution and principles