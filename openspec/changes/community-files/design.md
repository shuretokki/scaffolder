# Design

## Context

See proposal.md for the motivation.
`template/.github` already holds the issue forms and the PR template, credited to nixpkgs (MIT) in one REUSE annotation with `precedence = "aggregate"`.
Aggregate annotations stack, so a file matched by two of them would claim both licences.

## Goals / Non-Goals

**Goals:**
- Render three files that pass `reuse lint` and survive `copier update`.
- Keep the Contributor Covenant text unchanged outside its two placeholder sections.

**Non-Goals:**
- Governance, support and funding files stay out of this change.
- Translations of the code of conduct stay out too.

## Decisions

- **Contributor Covenant 3.0 over 2.1.** The owner chose 3.0. It has a built-in enforcement ladder, and its text marks the two sections a project must fill.
  Source: `EthicalSource/contributor_covenant`, file `content/version/3/0/code_of_conduct.md`.
  Its repository code is Hippocratic-3.0, but the page text states CC BY-SA 4.0, and that is the licence to credit.
- **Contact as a copier question.** `conduct_contact` has no default, so no render ships a made-up address. It is a plain `str` and takes an address or a link.
  Noreply addresses cannot receive mail, which is why the owner's own address is not a default.
- **Enforcement section kept as written.** Upstream says projects may keep the suggested remedies. This template removes only the `[NOTE: ...]` markers and keeps the ladder text.
- **REUSE through a later `override` annotation.** Put it after the `.github/**` entry, with the path of the code of conduct only. The last matching annotation wins, and the credit line reads `Organization for Ethical Source`.
  Alternative: list the nixpkgs files one by one. That is longer and breaks whenever a template file is added.
- **CONTRIBUTING from the nixpkgs structure, shortened.** It keeps the sections that fit any project: how to report, how to propose a change, and the commit and pull request rules. Package rules from nixpkgs are dropped. It is MIT, so the existing credit covers it.
  Alternative: `github/opensource.guide` (CC BY 4.0) needs a second credit entry and reads as an essay, not a rule list.
- **SECURITY without a URL.** The file points to the Security tab, so it needs no owner or repository name and works in a fork. It also says to enable private reporting, which is off on a new repository.
- **Jinja only where a value is needed.** `SECURITY.md` has no variable, so it stays a plain file.

## Risks / Trade-offs

- CC BY-SA 4.0 is ShareAlike → keep the file separate, keep its licence line, and say so in the README when it exists (sc-l83).
- `copier update` asks a question with no default → document `-d conduct_contact=...` for scripted updates.
- Private reporting is off by default on new repositories → the policy says to enable it, and the future setup recipe should too.
- GitHub rendering stays untested until the first push of a rendered project (sc-ggr).
