# unkernel（カタログ項目）

Linux カーネル自体を WebAssembly 化し、ブラウザや Node 上で本物の Linux を
1秒未満で起動する OSS。**本体はこのリポジトリには含まれません**
（npm パッケージ全体は MIT AND GPL-2.0-only、カーネルは GPL-2.0-or-later）。
入手は上流の正規配布から。

- 上流: https://github.com/pithings/unkernel
- ライセンス: MIT AND GPL-2.0-only（パッケージ全体）／SDK 部分は MIT
- 確認日: 2026-12-04

## このスタックでの役割

「隔離実行」層。信頼できないコード・スキルの試走先。自作の安全ラッパーを
本体層に収録している：[sandbox-tools/unkernel-sandbox/](../sandbox-tools/unkernel-sandbox/)

## 実測・導入ノート

- **JSPI フラグ問題**：Node 24 では素の `npx -y unkernel` が
  `BootError: This engine has no JSPI` で起動しない。
  `node --experimental-wasm-jspi` で cli.mjs を直接起動する必要がある
  （収録ラッパーが内包）。
- **CLI版のネットワークは既定 ON**（ブラウザ版と違う）。ホストソケット
  直接のユーザーモード NAT が既定で有効なので、試走用途では `--no-net`
  を必ず付ける。ラッパーの既定にしている理由がこれ。
- 性能は二面性がある：fork/syscall 系は速いが、純粋計算はネイティブ比で
  数十〜200倍遅い。動作確認専用で、本番計算には使えない。
- データディスク（`--data`）を付けなければ終了時に変更が消える。
  この「使い捨て」が試走用途の本体。
