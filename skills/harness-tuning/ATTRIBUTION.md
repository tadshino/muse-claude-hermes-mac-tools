# Attribution — harness-tuning

This skill document is an original procedure written by the maintainer of
this repository. It is **adapted from the concepts** of Harness², a research
project by Google Research:

- Paper: Xu et al., *Harness²: Recursive Agent Harnessing for an Open
  World*, arXiv:2610.14224
- Repository: https://github.com/google-research/harness2 (Apache-2.0)

What was taken over is the *method*: the model-plus-harness framing, the
eight-component decomposition of a harness, the Propose–Probe–Compose
discipline of comparing behaviour before and after a change on fixed tasks,
and the experience-file format for recording what a change actually did
(helped / hurt / no observed effect / confounded). No upstream code is
copied, and the Harness² software itself is not used or required.

## Deliberate deviations from Harness²

These differences are intentional, and the skill states them up front:

1. **Guardrails are not a tuning target.** Harness² treats guardrails as
   one of the editable components. This skill excludes safety settings,
   permission rules and approval gates from improvement work.
2. **Human approval instead of an automatic loop.** Harness² improves the
   harness in an unattended recursive loop. Here, applying a change to a
   live profile always requires the human's approval of the specific diff.
3. **Execution conditions.** The original executor runs with unrestricted
   network access and sandboxing disabled. This skill does not carry those
   conditions over; evaluation is limited to before/after comparison runs
   on a small, fixed set of probe tasks under the profile's normal
   permissions.
4. **No paid routes.** The original's real runs assume paid Vertex AI
   endpoints with no built-in spend cap. This skill is designed to run
   within free tiers or already-contracted models only.
5. **Experience library, scaled down.** The original's per-domain lessons
   library becomes one experience file per profile, kept under version
   control.

## License

This skill document (SKILL.md and this note) is released under the MIT
License, as part of this repository. The Harness² paper and repository
remain under their own terms (Apache-2.0); this note is the attribution
for the concepts adapted from them.

---

日本語要約：本スキルは Google Research の Harness²（Apache-2.0、論文
arXiv:2610.14224）の「概念」を翻案した独自の手順書で、上流コードの
コピーではありません。意図的な相違点は、(1) ガードレールを改善対象から
外す、(2) 自動ループではなく人間の承認を挟む、(3) ネットワーク無制限＋
サンドボックス無効の実行条件を持ち込まない、(4) 課金経路を使わない、
(5) 教訓ライブラリをプロファイル単位のファイルに縮約する、の5点です。
