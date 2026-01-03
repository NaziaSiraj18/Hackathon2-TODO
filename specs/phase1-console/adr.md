# ADR: Storage and Architecture for Phase 1 Todo In-Memory Python Console App

## Context

The Hackathon requires the development of a simple in-memory console application to implement basic todo features using spec-driven development. The application needs to support 5 basic operations: Add tasks with title and description, Delete tasks by ID, Update task details, View task list with status indicators, and Mark tasks as complete/incomplete. The solution must follow the principles of simplicity, using only Python standard library components without external dependencies, and be developed using Claude Code and Spec-Kit Plus following spec-driven development practices.

## Decision

We will implement the following architectural decisions:

- **Storage**: Use a global dictionary for task storage with auto-incrementing integer IDs as keys
- **Modular Structure**: 
  - `models.py` for data models and task structure
  - `services.py` for business logic and task operations
  - `cli.py` for command-line interface and user interaction
  - `main.py` as the entry point
- **Environment Management**: Use UV for Python environment management as specified in the requirements
- **Testing**: Use pytest for test-driven development (optional but recommended)

## Status

Proposed

## Consequences

**Positive:**
- Simple implementation that aligns with the hackathon's simplicity requirement
- No persistence means faster development and easier testing
- Easy evolution to Phase II with more complex storage solutions
- Aligns with the no-external-dependencies requirement
- Follows clean code principles with modular structure
- Facilitates spec-driven development approach

**Negative:**
- Data is ephemeral and will be lost when the application exits
- Not suitable for production use without persistence
- Global state may present challenges for future multi-user features

## Alternatives Considered

- **List vs Dictionary for Storage**: We considered using a list of task objects, but chose a dictionary with auto-incrementing IDs as keys to allow for efficient task lookup by ID, which is required for update, delete, and toggle operations.

- **No UV for Environment Management**: While we could have used standard venv, the hackathon PDF specifically requires the use of UV for project management, so we're following that requirement.

- **Monolithic vs Modular Structure**: We could have implemented everything in a single file, but the modular approach supports clean code principles and makes the code easier to understand and maintain.

## References

- [spec.md](./spec.md) - Detailed specification for the todo application
- [plan.md](./plan.md) - Implementation plan for the todo application
- Hackathon PDF deliverables including CLAUDE.md for Claude Code instructions