# Research: Phase I — Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document captures research findings for implementing the Phase I console-based todo application. Given the deliberately constrained scope (Python standard library only, in-memory storage, no external dependencies), research focuses on best practices for clean Python console applications.

## Research Topics

### 1. Python Project Structure

**Decision**: Use `src/` layout with subpackages for layers

**Rationale**:
- `src/` layout prevents accidental imports from project root
- Subpackages (models, services, cli) enforce layer separation
- Aligns with modern Python packaging conventions (PEP 517/518)
- Compatible with UV for dependency management

**Alternatives Considered**:
- Flat structure (single module): Rejected - insufficient separation for teaching purposes
- Package-per-feature: Rejected - overkill for single-feature application

### 2. Task Data Structure

**Decision**: Use `dataclass` for Task entity

**Rationale**:
- Built into Python standard library (no external dependencies)
- Automatic `__init__`, `__repr__`, `__eq__` generation
- Clear, declarative field definitions
- Supports type hints for documentation

**Alternatives Considered**:
- Named tuple: Rejected - immutable, harder to update status
- Plain dict: Rejected - no type safety, less readable
- Custom class: Rejected - more boilerplate than dataclass

### 3. Task Collection Storage

**Decision**: Use `dict[int, Task]` with sequential ID counter

**Rationale**:
- O(1) lookup, insert, and delete by ID
- Natural mapping of ID → Task
- Simple ID generation with counter
- Easy iteration with `.values()`

**Alternatives Considered**:
- List with linear search: Rejected - O(n) lookup by ID
- OrderedDict: Rejected - insertion order not required
- Custom collection class: Rejected - unnecessary abstraction

### 4. Status Representation

**Decision**: Use string literals ("pending", "completed")

**Rationale**:
- Human-readable in output without conversion
- Simple equality comparison
- No enum import needed (keeps code minimal)
- Aligns with target audience learning Python basics

**Alternatives Considered**:
- Enum class: Rejected - adds complexity for beginners
- Boolean (is_completed): Rejected - less extensible if future phases add states
- Integer codes: Rejected - less readable

### 5. Console Input/Output Pattern

**Decision**: Use `input()` for user input, `print()` for output

**Rationale**:
- Standard library, no dependencies
- Universal across platforms
- Familiar to Python learners
- Sufficient for simple menu-driven interface

**Alternatives Considered**:
- Click library: Rejected - external dependency
- argparse: Rejected - designed for command-line args, not interactive menus
- Rich/curses: Rejected - external dependency or platform-specific

### 6. Menu Loop Pattern

**Decision**: While loop with match-case dispatch

**Rationale**:
- `match-case` (Python 3.10+) provides clean option routing
- Explicit exit condition via menu option
- Natural place for input validation
- Easy to extend with new options

**Alternatives Considered**:
- Function dispatch dict: Rejected - less readable for beginners
- if-elif chain: Acceptable but match-case is cleaner in Python 3.13+

### 7. Error Handling Strategy

**Decision**: Return-based error communication (no exceptions for business logic)

**Rationale**:
- Keeps control flow explicit and simple
- CLI layer handles all user-facing messages
- Service layer returns success/failure indicators
- Avoids exception handling complexity for learners

**Alternatives Considered**:
- Custom exceptions: Rejected - overkill for simple validation
- Result type: Rejected - not in standard library, adds complexity

### 8. Input Validation Approach

**Decision**: Validate at CLI layer before calling service

**Rationale**:
- Fail fast with user-friendly messages
- Keep service layer focused on business logic
- Clear separation of concerns
- Single place for all user input handling

**Alternatives Considered**:
- Validate in service layer: Rejected - mixes concerns
- Validate in both: Rejected - redundant

## Resolved Clarifications

All technical context items were resolved from the user's input:

| Item | Resolution |
|------|------------|
| Language/Version | Python 3.13+ (specified) |
| Dependencies | None - standard library only (specified) |
| Storage | In-memory dict (specified) |
| Testing | Manual only for Phase I (specified) |
| Platform | Cross-platform console (implicit from Python) |

## Best Practices Applied

1. **Separation of Concerns**: Three distinct layers with clear responsibilities
2. **Single Responsibility**: Each module/class has one job
3. **YAGNI**: No features beyond current requirements
4. **Clean Code**: Descriptive names, small functions, minimal comments
5. **Defensive Input Handling**: Validate all user input at boundary

## Open Questions (None)

No unresolved questions. The scope is well-defined and all technical decisions align with the constraints.
