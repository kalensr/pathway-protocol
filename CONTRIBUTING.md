# Contributing

Pathway Protocol is currently a docs-first framework.

Contributions should make the framework easier to understand, adopt, evaluate, or safely extend.

## Good Contributions

- clearer onboarding
- better examples
- stronger eval cases
- improved templates
- sharper persona boundaries
- public-safe diagrams or explanations
- small runtime experiments that do not replace the docs-first contract

## Before You Open A Pull Request

Check that:

- the change is public-safe
- examples remain generic
- JSON files validate
- markdown links work
- the local model helper lane remains bounded
- the orchestrator remains accountable for final judgment
- any new routing rule has an example or eval case

## Public-Safety Rules

Do not add:

- private filesystem paths
- credentials or tokens
- hostnames or local endpoints
- company-specific references
- proprietary issue IDs
- raw internal prompts

## Review Standard

Use [docs/definition-of-done.md](docs/definition-of-done.md) before considering a framework change complete.
