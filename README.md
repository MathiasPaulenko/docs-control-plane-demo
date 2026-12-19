# payments-service

Demo service repository that runs the copyable documentation control plane from the
[technical documentation strategy guide](https://stackpractices.com/guides/technical-documentation-strategy-guide/).
The control files under `.github/` and `tools/docs/` are verbatim copies; only the team
handles in `CODEOWNERS` were replaced, as the example instructions require.

The service itself is a minimal payments client used to demonstrate the pull-request
guard. The pull request history of this repository is the evidence:

- PR #1 changes source code without documentation and the guard fails.
- PR #2 changes source code with the `docs-not-needed` bypass label and the guard skips.
- PR #3 changes source code together with the runbook and the guard passes.
