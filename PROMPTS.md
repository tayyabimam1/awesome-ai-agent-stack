# Prompts for Claude Code, Codex, Cursor & Gemini CLI

Copy-paste prompts for coding agents that build AI agents. Each one points the agent at the [Awesome AI Agent Stack](https://tayyabimam1.github.io/awesome-ai-agent-stack/) so it picks maintained, popular tools instead of guessing from stale training data.

They work in any agent that can read a URL: [Claude Code](https://github.com/anthropics/claude-code), [Codex CLI](https://github.com/openai/codex), [Cursor](https://cursor.com), [Gemini CLI](https://github.com/google-gemini/gemini-cli), [OpenCode](https://github.com/anomalyco/opencode). Replace the `<placeholders>`.

> **Tip:** In Claude Code, install the skill once and skip the URLs: `/plugin marketplace add tayyabimam1/awesome-ai-agent-stack` then `/plugin install ai-agent-stack@awesome-ai-agent-stack`.

## Contents

- [Pick a full agent stack](#pick-a-full-agent-stack)
- [Find alternatives to a tool](#find-alternatives-to-a-tool)
- [Scaffold an agent project](#scaffold-an-agent-project)
- [Add an MCP server](#add-an-mcp-server)
- [Add long-term memory](#add-long-term-memory)
- [Add RAG over your docs](#add-rag-over-your-docs)
- [Run agent code in a sandbox](#run-agent-code-in-a-sandbox)
- [Route between models and cut cost](#route-between-models-and-cut-cost)
- [Run it on local models](#run-it-on-local-models)
- [Add evals and tracing](#add-evals-and-tracing)
- [Write CLAUDE.md or AGENTS.md](#write-claudemd-or-agentsmd)
- [Turn a workflow into a skill](#turn-a-workflow-into-a-skill)
- [Audit your dependencies](#audit-your-dependencies)

## Pick a full agent stack

```text
I want to build <what the agent does> in <language>, deployed <self-hosted / cloud / on a laptop>.
Read https://tayyabimam1.github.io/awesome-ai-agent-stack/llms.txt and fetch only the category
files you need. For each layer (framework, memory, retrieval, tools/MCP, sandbox, model access,
evaluation) give me 2-3 candidates in a table: link, why it fits, stars, one trade-off.
Then recommend one per layer and explain how they connect. Don't write code yet.
```

## Find alternatives to a tool

```text
I use <tool>. Find it in https://tayyabimam1.github.io/awesome-ai-agent-stack/llms.txt
(open the category it belongs to) and list the 5 strongest alternatives in that sub-group.
Compare them on license, language, self-hostable, and what <tool> does that they don't.
```

## Scaffold an agent project

```text
Scaffold a minimal <language> agent using <framework> that <task>.
Before writing code, read the framework's README and current docs, not your memory.
Structure: one entry point, tools in their own module, config from env vars, a README with
run instructions. Add one test that runs the agent against a stubbed model. Keep it under
300 lines; no features I didn't ask for.
```

## Add an MCP server

```text
I need my agent to <access GitHub / query Postgres / browse the web / ...>.
Find the best-fit MCP server in
https://tayyabimam1.github.io/awesome-ai-agent-stack/mcp-servers-tool-integration.md
(prefer official servers, then the most-starred maintained one). Show me the config to add
it to this project's agent, the permissions it needs, and the smallest scope that works.
```

## Add long-term memory

```text
Our agent forgets users between sessions. Read
https://tayyabimam1.github.io/awesome-ai-agent-stack/memory-persistent-context.md and pick
a memory layer that fits this codebase (read the manifest first). Explain where memory is
written and read in our agent loop, then implement it behind one small interface with a test.
```

## Add RAG over your docs

```text
Add retrieval over <docs folder / site / PDFs>. Use
https://tayyabimam1.github.io/awesome-ai-agent-stack/rag-retrieval.md and
https://tayyabimam1.github.io/awesome-ai-agent-stack/document-processing-data-ingestion.md
to choose a parser, chunking strategy and vector store we can run <locally / on our infra>.
Build the ingestion script and a query function, and add 5 eval questions with expected answers.
```

## Run agent code in a sandbox

```text
Our agent executes code it writes. Pick an isolation option from
https://tayyabimam1.github.io/awesome-ai-agent-stack/sandboxes-browsers-computer-use.md
that fits <budget / self-hosted requirement>. Wire every code-execution tool call through it,
with a timeout, no network by default, and a test proving a file write can't escape.
```

## Route between models and cut cost

```text
Put a gateway in front of our LLM calls so we can switch providers and fall back on errors.
Choose from https://tayyabimam1.github.io/awesome-ai-agent-stack/model-gateways-routing.md
Route <cheap tasks> to a small model and <hard tasks> to a large one, log token cost per
request, and show me the diff before changing any call sites.
```

## Run it on local models

```text
Make this agent run fully offline on <GPU / Apple Silicon / CPU, RAM>. Use
https://tayyabimam1.github.io/awesome-ai-agent-stack/local-models-inference-hardware.md
to pick an inference server and a model size that fits. Keep the OpenAI-compatible
interface so the rest of the code doesn't change. Give me the exact commands to run it.
```

## Add evals and tracing

```text
We have no idea if prompt changes make the agent better or worse. Pick one eval framework
and one tracing tool from
https://tayyabimam1.github.io/awesome-ai-agent-stack/evaluation-observability-code-review.md
Add tracing to every LLM and tool call, and an eval suite of 10 real cases from our logs or
tests that runs in CI and fails on regression.
```

## Write CLAUDE.md or AGENTS.md

```text
Write a <CLAUDE.md for Claude Code / AGENTS.md for Codex and other agents> for this repo.
Read the code first. Include only what an agent can't infer quickly: build/test/lint
commands, architecture in a few bullets, conventions that differ from defaults, and gotchas.
Under 100 lines. No generic advice like "write clean code".
```

## Turn a workflow into a skill

```text
I keep asking you to <repeated task>. Turn it into an agent skill: a folder with SKILL.md
(name, a description that says when to use it, then numbered steps) plus any script it needs.
Look at examples in
https://tayyabimam1.github.io/awesome-ai-agent-stack/skills-plugins-context-engineering.md
first. Put it in <.claude/skills/ or ~/.codex/skills/> and test it on one real case.
```

## Audit your dependencies

```text
List every AI/agent library this project depends on. For each, check it against
https://tayyabimam1.github.io/awesome-ai-agent-stack/llms.txt : is it listed, is there a
more maintained or more popular alternative in the same sub-group? Report a table; change nothing.
```

---

Have a prompt that works well? [Open a pull request](https://github.com/tayyabimam1/awesome-ai-agent-stack/edit/main/PROMPTS.md) — one prompt per PR, tested in at least one agent.
