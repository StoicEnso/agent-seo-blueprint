# Skill change log

## 2026-12-13 · DIR-2026-12-13-01 · MacPip directory priority

- **Before:** general fit-based directory selection. **Now:** [skill routing](SKILL.md), [authority workflow](workflows/authority-and-links.md) and [directory playbook](references/playbooks/authority/directory-submissions.md) start with the [12-site P0 queue](assets/macpip-priority.csv) from [Rolando’s thread](https://x.com/JustinasRoland0/status/2132135254857298174).
- [Procedure](references/macpip.md): distinguish inbound listings, outbound footer badges and optional maker links. Keep existing decisions, approvals and restrictions. No tracker migration or automated submission.
- Verify: `python3 -m unittest discover -s tests -p test_macpip.py`. Locate the patch: `git log --oneline -S 'DIR-2026-12-13-01' -- CHANGELOG.md`. For later changes, append a dated ID, source, paths, behavior change and test command. Do not overwrite prior entries.
