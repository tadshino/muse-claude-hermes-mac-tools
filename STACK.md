# 便利セット（AIスタッフ・スタック）構成案内

このリポジトリの「便利セット」は、1台の Mac の上で AI エージェントに実務を
させるために私たちが実際に組み上げた構成（スタック）の、再利用できる部分を
まとめたものです。全体は2層になっています。

- **本体層**：自作のツール・スキル文書そのもの。このリポジトリに収録し、
  MIT ライセンスで配布します。
- **カタログ層**：第三者のソフト。本体は再配布せず、公式リンク＋ライセンス＋
  私たちの実測・導入ノート（[catalog/](catalog/)）で案内します。本体は
  上流の正規配布経路から入手してください。再配布がライセンス上可能な
  ものでもこの方針にしているのは、鮮度・安全性・保守のためです。

## スタック全体図

| 層 | 役割 | 採用品 | 形態 |
|---|---|---|---|
| 土台 | エージェント基盤 | Hermes Agent | [カタログ](catalog/hermes-agent.md) |
| 頭脳の供給 | 無料LLMゲートウェイ | FreeLLMAPI（主）／OmniRoute（比較・予備） | [カタログ](catalog/freellmapi.md)／[カタログ](catalog/omniroute.md) |
| 固定と測定 | モデルの固定・経路の週次測定 | pin_free_gateway_model スキル（収録済み）＋経路ベンチ（第2弾で収録予定） | 本体＋カタログ |
| 検証 | スキルの事前スキャン、成果物の検証 | SkillSpector／verify_subordinate_ai_output スキル（収録済み） | [カタログ](catalog/skillspector.md)＋本体 |
| 隔離実行 | 信頼できないコード・スキルの試走 | unkernel＋自作ラッパー | [カタログ](catalog/unkernel.md)＋[本体](sandbox-tools/unkernel-sandbox/) |
| 改善 | ハーネスの対照実行による改善 | harness-tuning スキル／原典 Harness² | [本体](skills/harness-tuning/SKILL.md)＋[カタログ](catalog/harness2.md) |
| 制作 | 動画の生成（ナレーション＋映像） | VOICEVOX＋HyperFrames（ナレーション生成スクリプトは第2弾で収録予定） | [カタログ](catalog/voicevox.md)／[カタログ](catalog/hyperframes.md) |
| 運用 | 使用量の集計、失敗時の自動切替 | hermes_usage（収録済み）、フェイルオーバー雛形（第2弾で収録予定） | [本体](hermes-ops/) |

## ライセンスについての注意

- 本体層（自作部分）は MIT ライセンスです。
- カタログ層の各ソフトは、それぞれの上流ライセンスに従います。この
  リポジトリには本体を含めていません。特に unkernel（GPL系を含む）と
  VOICEVOX（LGPL＋キャラクター個別規約）は「リンクのみ」です。
- カタログ項目には確認日（`verified_at`）を持たせています。バージョン・
  無料枠・制限は変わりやすいので、導入時は上流の最新情報を確認して
  ください。

## 安全についての注意

- サンドボックスラッパーのような「利用者の機械でコマンドを実行する」類の
  ツールは、前提と注意を各フォルダの README に書いてあります。使う前に
  必ず読んでください。
- 認証情報はこのリポジトリのどこにも含まれていません。各ツールは環境変数
  等から読む設計です（[AGENTS.md](AGENTS.md) の安全注意も参照）。

English summary: This page maps the whole "AI staff stack" we run on one
Mac. Original tools and skills live in this repository under MIT (the
"body" layer). Third-party software is **not** redistributed: the
[catalog/](catalog/) layer links to the official upstream and adds our own
field notes from real use, with a `verified_at` date on every entry.
