# Project Context Template

Copy this file to `templates/project-context/<your-project>.md` (or another location of your choice) and populate the sections that apply to your project. Leave optional sections blank or remove them.

This document helps the Chief Orchestrator and specialist agents understand your project so they can delegate work, enforce governance, and produce relevant guidance. It is separate from the multi-agent system's own configuration under `.kilo/`.

## Required sections

### Project name
<short name used to identify the project>

### Purpose
<one or two sentences describing what the project does and the problem it solves>

### Primary deliverable
<the main artifact the project produces, e.g. an application, a library, a service>

## Optional sections

### Business context
<background, stakeholders, users, and constraints that shape the project>

### Main requirements
<high-level functional and non-functional requirements; acceptance criteria may be added as tasks are created>

### Technology stack
<languages, frameworks, libraries, and tools used or planned. Leave blank if undecided.>

### Architecture
<system boundaries, components, interfaces, data architecture, and deployment model. Leave blank if undecided.>

### Repository structure
<top-level directories and their purpose, e.g. source code, tests, documentation>

### Development commands
<commands to build, run, lint, test, and format the project>

### Testing commands
<commands to run unit, integration, and end-to-end tests>

### Coding conventions
<naming, formatting, error-handling, logging, and documentation conventions>

### Important constraints
<hard requirements, limitations, or decisions that agents must respect>

### Security considerations
<authentication, authorization, secrets handling, data protection, and integration risks>

### Deployment information
<how and where the project is deployed, if applicable>

### Known limitations
<gaps, technical debt, or unsupported areas agents should be aware of>

### Decisions requiring approval
<decisions that must be escalated to the Product Owner before proceeding, per `docs/governance/authority-and-approval.md`>

## How agents use this document

- The Chief Orchestrator reads this document to understand scope and constraints before decomposing work.
- Specialists consult it for context when producing requirements, designs, implementations, and reviews.
- Agents must not invent facts for blank sections; they ask you for clarification instead.
