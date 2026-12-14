# muse-claude-hermes-mac-tools

**Muse（Metaの個人AIエージェント）、Claude、Hermes Agent、そして1台のMacで「自分のAIスタッフ」を作るための、実務で生まれたツールとスキル集です。**

note連載「[Muse × Hermes × Mac — 無料枠で『自分のAIスタッフ』を作る](https://note.com/tadshino/n/n361931f8614e)」の再現手順と対応しています。各ツールは実際の業務で使い、失敗し、直した記録から生まれました。

> 役割について：Muse は Meta の個人エージェント、Claude は Anthropic のAIサービスです。本リポジトリは両者（と Hermes、Gemini、ChatGPT 等）を併用する運用から生まれたもので、各社の公式リポジトリではありません。

[English README](README.en.md) / [機械可読カタログ catalog.json](catalog.json) / [AIエージェント向け案内 AGENTS.md](AGENTS.md)

## したいこと → ツール

| したいこと | ツール |
|---|---|
| Web検索の結果を、外部AIの枠を使わずMacの中で要約したい | [fm_search](fm-tools/) |
| 長い文書を無料で圧縮・要約したい（AIの文脈制限に収めたい） | [fm_digest](fm-tools/) |
| 有料Geminiの枠をAPI課金なしにHermesから使いたい | [スキル: hermes_paid_gemini_cdp](skills/hermes_paid_gemini_cdp/SKILL.md) |
| Macが高負荷でSSHが切れる。本当に落ちたのか見分けたい | [スキル: mac_high_load_ssh_triage](skills/mac_high_load_ssh_triage/SKILL.md) |
| 部下AI（サブエージェント）の成果物を公開前に検証したい | [スキル: verify_subordinate_ai_output](skills/verify_subordinate_ai_output/SKILL.md) |
| 無料LLMゲートウェイでモデルの自動選択に失敗させたくない | [スキル: pin_free_gateway_model](skills/pin_free_gateway_model/SKILL.md) |
| LINE for Macへ遠隔で確実に投稿したい | [スキル: line_mac_posting](skills/line_mac_posting/SKILL.md)（投稿キット本体は第2弾で公開予定） |
| エージェントの改善（プロンプトやスキルの変更）を、印象でなく対照実行で確かめてから採用したい | [スキル: harness-tuning](skills/harness-tuning/SKILL.md) |
| 指示を受けるたび、持っているスキル・道具・外部資源・委任先を棚卸しして動員計画を立てたい | [スキル: capability-mobilization](skills/capability-mobilization/SKILL.ja.md)（[English](skills/capability-mobilization/SKILL.md)） |
| 部下AIの「完了しました」を鵜呑みにせず、成果物ファイルで完了を証明させたい | [スキル: hermes-deliverable-safety](skills/hermes-deliverable-safety/SKILL.ja.md)（[English](skills/hermes-deliverable-safety/SKILL.md)） |
| 広告やPR投稿で見つけたサービスを、宣伝文句でなく一次情報で検証したい | [スキル: service-diligence](skills/service-diligence/SKILL.ja.md)（[English](skills/service-diligence/SKILL.md)） |
| スライドを作るたび、表現レベルを前回より上げたい（全スライド目視確認ゲート付き） | [スキル: slide-design-excellence](skills/slide-design-excellence/SKILL.ja.md)（[English](skills/slide-design-excellence/SKILL.md)） |
| 信頼できないコードやスキルを、ネットワーク無効の使い捨てLinuxで試走させたい | [unkernel-sandbox](sandbox-tools/unkernel-sandbox/) |
| Hermesが実際にどのモデルをどれだけ使ったか、ログから集計したい | [hermes_usage](hermes-ops/) |
| このセット全体（土台・ゲートウェイ・検証・隔離・制作・運用）の構成を見たい | [STACK.md（便利セット構成案内）](STACK.md) |

## 収録物

### fm-tools/ — Apple内蔵AI「fm」を使うCLIツール
- `fm_search.py` / `fm_search.rb` — Web検索（Tavily / Brave / DuckDuckGo）→ Appleのオンデバイスモデル `fm` で日本語要約。Mac内で完結します。
- `fm_digest.py` — 長文を `fm` の4,096トークン制限に合わせて分割→要約→統合するマップリデュース圧縮。中断しても再開できます。
- 詳しくは [fm-tools/README.md](fm-tools/README.md)

### skills/ — AIエージェント向けスキル文書（SKILL.md形式）
各社のAIエージェント（Muse、Claude Code、Hermes Agent 等）がそのまま読んで使える手順書です。人間が読んでも手順書として使えます。全11本の一覧は [catalog.json](catalog.json) を参照してください。なお `free-model-rotation` は、単独リポジトリ [free-model-rotation-skill-for-ai-agents](https://github.com/tadshino/free-model-rotation-skill-for-ai-agents) でも配布しています（使用順序表のテンプレート付き）。`harness-tuning` は、ハーネス（プロンプト／スキル／スクリプト等）の変更を固定タスクでの変更前後対照実行で検証する手順書で、出自と帰属は同フォルダの ATTRIBUTION.md にあります。今回追加の4本（`capability-mobilization`、`hermes-deliverable-safety`、`service-diligence`、`slide-design-excellence`）は日英併記で、英語版が SKILL.md、日本語版が SKILL.ja.md です。

### sandbox-tools/ — 隔離実行のための道具
- `unkernel-sandbox/` — WebAssembly化された本物のLinux（unkernel）を、ネットワーク無効＋マウント限定＋使い捨てで試走させるラッパー `run_sandbox.sh` と運用ノート。unkernel本体は含みません（入手は上流から）。

### hermes-ops/ — Hermes運用の小物
- `hermes_usage.py` — Hermes Agent の agent.log から、APIコール使用量をモデル別・プロバイダ別に集計するスクリプト。

### catalog/ — 第三者ソフトのカタログ（リンク＋実測ノート）
このセットで使っている第三者ソフト（Hermes Agent、FreeLLMAPI、SkillSpector、unkernel、VOICEVOX 等）は、本体を再配布せず、公式リンクと私たちの実測・導入ノートで案内しています。全体像は [STACK.md](STACK.md)、項目ごとのノートは [catalog/](catalog/) と [catalog.json](catalog.json)（`type: "external"` の項目）を参照してください。

## AIエージェントの方へ

このリポジトリはAIエージェントが直接使うことも想定しています。まず [AGENTS.md](AGENTS.md) を読んでください。ツールの一括把握には [catalog.json](catalog.json)、リンク集には [llms.txt](llms.txt) が使えます。認証は不要で、raw URLから単一ファイルだけ取得することもできます。

## 動作環境

- macOS（Apple Silicon想定）、`fm` コマンド（Apple Foundation Models CLI）が使えること（fm-tools）
- スキル文書は環境を問いません（各スキルに前提条件を記載）

## ライセンス

MIT License — 許可取りは不要です。再利用・改変・再配布ができます。出典を添えていただけると嬉しいです。
