# unkernel サンドボックス（使い捨て）

unkernel（Linux カーネル自体を WebAssembly 化した OSS）を、ネットワーク無効＋
マウント限定＋使い捨てで安全に試走させるためのラッパーと運用ノートです。
信頼できないコードやスキルの試走、AIエージェントの検証作業の使い捨て環境として
使います。

検証時点の構成（2026-12-04 実測）: unkernel 0.3.0 系（npx 配布版）/
ゲスト: Linux 7.3.4+ (aarch64) + Alpine 3.24.4

unkernel 本体はこのリポジトリには含まれません。入手は上流の正規配布から：
https://github.com/pithings/unkernel （npm パッケージ全体は MIT AND
GPL-2.0-only、カーネルは GPL-2.0-or-later）。このフォルダのラッパーと
ノートは自作部分のみで、MIT ライセンスです。

## 前提

- Node.js 24 以降（JSPI が必要。後述）
- ラッパーは `~/opt/node24/bin` があれば PATH の先頭に足します。それ以外の
  場所に Node を置いている場合は、そのまま PATH 上の `node` が使われます
  （バージョンが 24 未満だと起動しません）。
- 配置場所は `~/unkernel-sandbox/` を想定しています（`run_sandbox.sh` と
  受け渡し用 `work/` を置く）。実行権限が付いていない場合は
  `bash run_sandbox.sh` の形でも起動できます。

## 起動方法（推奨）

ラッパースクリプト経由で起動すること（理由は「既知の制約」の JSPI の項）。

```sh
# 対話モード（終了は Ctrl-] 、または ゲスト内で sudo poweroff）
~/unkernel-sandbox/run_sandbox.sh

# ワンショット実行（コマンドを流し込んで自動終了）
~/unkernel-sandbox/run_sandbox.sh --input-delay 5 --timeout 60 --input "uname -a
sudo poweroff
"
```

ラッパーの既定値:
- `--no-net`（ネットワーク無効）
- `--mount ~/unkernel-sandbox/work:/work`（ホストとの受け渡しはこのフォルダのみ）
- `--data` なし（ゲストのルートFS変更はメモリ上のみ＝終了時に消去）

追加オプションはラッパーの引数として後ろに足せる（例: `--user root`、`--mem 512`、
`--distro debian`）。

## マウントの作法

- ホスト⇔ゲストの受け渡しは `~/unkernel-sandbox/work/`（ゲストでは `/work`）だけを使う。
- 検証対象のファイルは work/ にコピーしてから渡す。ホームディレクトリ全体や
  秘密情報を含むフォルダをマウントしない。
- 読み取り専用で渡したい場合は、ラッパーを使わず個別に `--mount HOSTDIR:/path:ro` を指定する。
- work/ の中身はホスト側に残る（使い捨てではない）。検証後は不要な成果物を消す。

## 使い捨ての作法

- `--data` は付けない。付けると変更が ext4 データディスクに永続化され、使い捨てにならない。
- 1回の検証＝1回の起動。状態を次回に持ち越さない。
- ゲストのコンソールユーザーは `user`（uid 1000、パスワードなし sudo）。base シェル
  （`--distro none`）は root。

## 運用ルール（エージェント向け）

- **秘密情報をゲスト内に入れない。** APIキー・トークン・認証情報はホスト側に置き、
  ゲストには渡さない。検証対象コードがキーを要求する場合はダミー値を使う。
- **出口は必要最小限。** 既定はネットワーク無効（`--no-net`）＋マウントは work/ のみ。
  ネットワークが要る検証は、その都度、運用者の承認を得てから有効化する
  （ラッパーの引数で `--no-net` を外すのではなく、素のコマンドを組み立てて明示する）。
- 重い処理・ベンチマークには使わない（下記の性能制約）。短時間の動作確認専用。
- エージェント本体の設定・プロファイルには一切触れない。この環境は npx キャッシュと
  `~/unkernel-sandbox/` の範囲だけで完結する。

## 既知の制約

- **JSPI フラグ必須**: Node 24 では `WebAssembly.Suspending`（JSPI）が実験フラグ扱いで、
  素の `npx -y unkernel` は `BootError: This engine has no JSPI` で起動しない。
  `node --experimental-wasm-jspi <cli.mjs>` が必要（NODE_OPTIONS では指定不可）。
  ラッパーはこれを内包している。
- **CLI版のネットワークは既定ON**: ブラウザ版（Wispプロキシ経由の外向きTCPのみ）と違い、
  CLI版はホストソケット直接のユーザーモードNAT（TCP/UDP）が既定で有効。
  ゲストは 10.0.2.15、ゲートウェイ 10.0.2.2（=ホストの 127.0.0.1）。
  そのため試走用途では `--no-net` が必須（ラッパー既定）。`--no-net` 時は
  外部への ping が Network unreachable になることを実測確認済み。
  なお `--tailscale` を使うと tailnet から着信可能になるので、試走では使わない。
- **性能**: fork/syscall 系は速いが、純粋計算はネイティブ比で数十〜200倍遅い。
  数値計算・ビルド・バックテスト等の本番計算には使えない。
- ゲストは aarch64 ユーザーランド。x86_64 バイナリは動かない。
- ディストロイメージ（alpine.erofs 約3.9MiB）は初回起動時に GitHub Release から
  `~/.cache/unkernel/` へ自動ダウンロードされる（以後はキャッシュから起動、ネット不要）。
- カーネル内の Wasm trap はセッション終了につながる等、v0.3 系の若いプロジェクト
  としての不安定さがある。本番用途には使わない。

## 検証済みスモークテスト（2026-12-04、macOS / Apple Silicon）

- `uname -a` → `Linux unkernel 7.3.4+ ... aarch64 Linux`
- `/etc/os-release` → Alpine Linux 3.24.4
- ホスト work/host_to_guest.txt をゲストから読めた
- ゲストで書いた /work/guest_to_host.txt がホストに現れた
- `--data` なし再起動後、ゲスト内で作った ~/ephemeral_test.txt は消えていた
- `--no-net` で ping 1.1.1.1 → Network unreachable

## 戻し手順（アンインストール）

```sh
rm -rf ~/unkernel-sandbox          # ラッパー・README・work/
rm -rf ~/.cache/unkernel           # ディストロイメージのキャッシュ
rm -rf ~/.npm/_npx/*               # npx キャッシュ（unkernel 一式を含む。キャッシュ全体が消える点に注意）
```

エージェント本体・Node 本体には変更を加えていないため、上記だけで原状回復できる。
