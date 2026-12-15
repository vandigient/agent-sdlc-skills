# Context engineering

## 02.1 Instruction scope and precedence

**Instruction scope** means where a rule applies. **Precedence** means which applicable rule wins.

**Say this to an AI**

> Map root and package instructions for one file.

**Check** — The agent selects the correct package command and explains why.

## 02.2 Bootstrap and build

**Bootstrap** means preparing a usable environment. **Build** means transforming sources into artifacts.

**Say this to an AI**

> Document prerequisites and the locked install command.

**Check** — A fresh workspace reaches the first test without private hints.

## 02.3 Repository map and dependency graph

**Repository map** means where components live. **Dependency graph** means which components rely on others.

**Say this to an AI**

> Trace a request from entry point to storage.

**Check** — Every named path resolves and the trace matches imports.
