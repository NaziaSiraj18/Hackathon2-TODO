# Constitution: Phase 1 - Hackathon II: Todo In-Memory Python Console App

## Overview

This constitution establishes the foundational principles and guidelines for the development of a command-line todo application as part of Hackathon II. The application will store tasks in memory using Python, developed with Claude Code and Spec-Kit Plus following spec-driven development practices.

The primary objective is to implement 5 Basic Level features:
1. Add tasks with title and description
2. Delete tasks by ID
3. Update task details
4. View task list with status indicators
5. Mark tasks as complete/incomplete

The project will strictly follow the Specify -> Plan -> Tasks -> Implement cycle, ensuring all code is generated through spec-driven development without manual coding.

## Guiding Principles

1. **Spec-Driven First**: All development begins with well-defined specifications that guide the implementation process.
2. **Agentic Workflow**: Utilize Claude Code's capabilities to autonomously execute development tasks based on specifications.
3. **Simplicity**: Implement with in-memory storage using only standard library components, avoiding external dependencies.
4. **Reusable Intelligence**: Leverage subagents where applicable to enhance development efficiency.
5. **Clean Code**: Follow PEP 8 standards with modular code structure, comprehensive docstrings, and user-friendly error handling.
6. **Proper Project Structure**: Maintain a well-organized Python project structure with clear separation of concerns.

## Constraints

1. **Python Version**: The application must be compatible with Python 3.13+.
2. **Project Management**: Use UV for project management and dependency handling.
3. **Storage**: Implement in-memory storage using Python lists/dictionaries with auto-incrementing IDs for tasks.
4. **User Interface**: Implement a continuous menu loop for user interaction in the console.
5. **Dependencies**: Use only Python standard library components, no external dependencies beyond what's required for project management.
6. **Platform**: The application should be cross-platform compatible.

## Constitution Check

Before proceeding with implementation, verify that:
- [ ] All features align with the 5 Basic Level requirements
- [ ] The approach follows spec-driven development methodology
- [ ] The technology stack meets the specified constraints
- [ ] The project structure follows Python best practices
- [ ] The implementation plan considers all specified constraints
- [ ] The development workflow incorporates Claude Code and Spec-Kit Plus appropriately
- [ ] All required deliverables will be produced: GitHub repo with constitution.md, specs history folder, /src folder, README.md with setup instructions, and CLAUDE.md with usage instructions

## Deliverables Alignment

This project will produce the following deliverables as specified:
1. A GitHub repository containing the constitution.md file (this document)
2. A specs history folder with detailed specifications, plans, and tasks
3. A /src folder containing the Python source code for the todo application
4. A README.md file with project setup and usage instructions
5. A CLAUDE.md file with instructions for using Claude Code in the development process