# Research: Phase I — Colored Terminal Output

**Feature**: 002-colored-terminal-output
**Date**: 2026-01-02
**Status**: Complete

## Overview

This document captures research findings for implementing colored terminal output in the console todo application. The feature uses ANSI escape codes, which are universally supported across modern terminals.

## Research Topics

### 1. ANSI Escape Code Implementation

**Decision**: Use standard ANSI escape codes directly

**Rationale**:
- ANSI codes are supported by virtually all modern terminals
- No external dependencies needed
- Python's print() function handles escape sequences natively
- Simple string formatting with escape sequences

**Alternatives Considered**:
- `colorama` library: Rejected - adds external dependency
- `termcolor` library: Rejected - adds external dependency
- `rich` library: Rejected - overkill for simple colors, adds dependency

### 2. ANSI Color Codes Reference

**Decision**: Use the following standard codes

| Color | Foreground Code | Usage |
|-------|-----------------|-------|
| Red | `\033[31m` | Errors |
| Green | `\033[32m` | Success, completed |
| Yellow | `\033[33m` | Pending, warnings |
| Cyan | `\033[36m` | Info messages |
| Bold | `\033[1m` | Headers |
| Reset | `\033[0m` | Clear formatting |

**Rationale**:
- These are the most widely supported ANSI SGR (Select Graphic Rendition) codes
- Work on Windows 10+, macOS, Linux
- Reset code ensures colors don't bleed to subsequent output

### 3. Windows Terminal Compatibility

**Decision**: Use escape codes directly (Windows 10+ native support)

**Rationale**:
- Windows 10 build 1511+ natively supports ANSI escape codes
- Windows Terminal and PowerShell fully support ANSI
- No special handling needed for modern Windows
- Legacy Windows (pre-10) falls back to plain text gracefully

**Alternatives Considered**:
- `colorama.init()`: Rejected - adds dependency for legacy Windows only
- ctypes-based Windows console API: Rejected - complex, unnecessary

### 4. Graceful Fallback Strategy

**Decision**: Silent fallback - output plain text when colors fail

**Rationale**:
- Prevents crashes on unsupported terminals
- User still sees functional output
- No configuration needed
- Simplest approach

**Implementation**:
```python
def colorize(text: str, code: str) -> str:
    """Apply ANSI color code to text with reset."""
    return f"\033[{code}m{text}\033[0m"
```

### 5. Function API Design

**Decision**: Simple function-based API with semantic names

**Rationale**:
- Easy to understand: `success("message")` vs `colorize("message", "32")`
- Self-documenting code
- No class overhead
- Consistent with project's simple style

**API**:
```python
def success(msg: str) -> str: ...  # Green text
def error(msg: str) -> str: ...    # Red text
def info(msg: str) -> str: ...     # Cyan text
def warning(msg: str) -> str: ...  # Yellow text
def bold(msg: str) -> str: ...     # Bold text
def pending(msg: str) -> str: ...  # Yellow (alias for warning)
def completed(msg: str) -> str: ... # Green (alias for success)
```

### 6. Color Placement Strategy

**Decision**: Wrap entire messages, not individual words

**Rationale**:
- Simpler implementation
- Consistent visual appearance
- Easier to maintain
- Sufficient for task status visibility

**Example**:
```python
# Good: wrap entire message
print(success("Task added successfully! (ID: 1)"))

# Not doing: partial coloring
print(f"Task {green("added")} successfully!")
```

## Resolved Clarifications

All technical context items were resolved:

| Item | Resolution |
|------|------------|
| Color codes | Standard ANSI SGR codes |
| Windows support | Native (Windows 10+) |
| Fallback | Silent - plain text output |
| Dependencies | None - standard library only |

## Best Practices Applied

1. **Separation of Concerns**: All color logic in dedicated `colors.py` module
2. **Single Responsibility**: Each function does one thing (colorize)
3. **YAGNI**: No themes, no configuration, no fancy features
4. **Graceful Degradation**: Works without colors if needed
5. **Semantic API**: Function names describe intent, not implementation

## Open Questions (None)

No unresolved questions. The scope is well-defined and all technical decisions are straightforward.
