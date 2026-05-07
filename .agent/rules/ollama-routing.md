---
trigger: always_on
---

trigger: always_on
description: Use specific Ollama tools for routine tasks

You MUST use these tools for the following scenarios:

1. Use `run_ollama_prompt` for:
   - Generating simple functions
   - Adding comments/docstrings
   - Explaining code snippets
   - Formatting code

2. Use `list_ollama_models` when asked about available models

3. Use `create_fastagent_script` and `run_fastagent_script` for:
   - Recurring tasks you do often
   - Standardized code generation

4. Use `run_workflow` for multi-step operations

You MUST handle these tasks yourself (don't use Ollama tools):
- Multi-file refactoring
- Architecture decisions
- Security-critical changes

Model preference: gemma4:26b for all `run_ollama_prompt` calls