# 最新 AI Agent Tech ニュースまとめ（2026年6月時点）

> 作成日: 2026-06-24
> フォーカス: Claude Code / OpenAI Codex の技術トピック

---

## 1. エグゼクティブサマリー

2026年のAIコーディングは「補完（completion）」から「委譲（delegation）」へと完全に軸足を移した、いわゆる **エージェント・エンジニアリング（agent engineering）の年** になっている。開発者はもはや1行の補完を依頼するのではなく、Issue・テスト・マイグレーション・リファクタ・クリーンアップといった**作業単位そのものをエージェントに委譲**するようになった。

- Gartner予測では、AIエージェントソフトウェアへの支出は2026年に **約2,065億ドル**（前年比 +139%）に達し、エンタープライズソフトウェアで最も急成長するセグメントになる見込み。
- ベンチマーク上は **Claude Code + Fable 5** と **Codex + GPT-5.5** がほぼ拮抗（後述）。
- 2大ツールはいずれも「リポジトリを編集するコーディングエージェント」から **「長時間稼働するエンジニアリング作業のためのエージェント・ワークスペース」** へと進化している。

---

## 2. Claude Code（Anthropic）の技術トピック

### 2.1 モデル関連

| 日付 | 項目 | 内容 |
|------|------|------|
| 2026-06-09 | **Claude Fable 5** | コード評価・ビジョンでSOTA級。 |
| 2026-05-25週 | **Claude Opus 4.8** | Max / Team Premium / Enterprise / API の新デフォルト。**high effort がデフォルト**、最難タスク向けに `/effort xhigh`。 |
| 2026-04-13週 | **Claude Opus 4.7** | Max / Team Premium の新デフォルトに。`xhigh` effort レベルと `/effort` インタラクティブスライダーを追加。 |
| 2026-05-25週 | **Fast mode** | Opus 4.8 上で $10/$50 per MTok で稼働（小型モデルへのダウングレードではなく、高速出力）。 |
| 2026-06-08週 | **`fallbackModel`** | 最大3つのフォールバックモデルを順番に試行する設定。 |

> ⚠️ **輸出規制の動き**: 2026-06-12付の米国政府の輸出管理指令により、**Fable 5 / Mythos 5 が export-suspended**。国籍によるリアルタイムのゲーティングができないため、一時的に全ユーザー向けにオフラインとなった経緯がある。

### 2.2 サブエージェント / エージェントチーム

- **サブエージェントが自分のサブエージェントを spawn 可能に**（バックグラウンドのチェーンは**最大5階層**まで）。
- **Dynamic Workflows（研究プレビュー）**: Claude が書いたスクリプトから**数十〜数百の並列サブエージェント**を1セッションで起動。コードベース規模のマイグレーション向け。
- `--agents` フラグはJSONを受け取り、frontmatter で以下を指定可能:
  `description / prompt / tools / disallowedTools / model / permissionMode / mcpServers / hooks / maxTurns / skills / initialPrompt / memory / effort / background / isolation / color`
- `mcpServers` フィールドで、メイン会話には無いMCPサーバーをサブエージェントに付与できる（inline サーバーは起動時に接続・終了時に切断、文字列参照は親セッションの接続を共有）。
- **Agent view（`claude agents`）**: 全Claude Codeセッションを1画面で俯瞰。「実行中 / ユーザー待ち / 完了」を可視化。

### 2.3 Auto Mode（権限の自動判定）

- 2026-03-23週に **Auto mode** が研究プレビューで登場。分類器（classifier）が権限プロンプトを処理し、安全なアクションは中断なしで実行、リスクのあるものはブロック。「全承認」と `--dangerously-skip-permissions` の中間。
- **対応プランの拡大**: Pro（Sonnet 4.6対応）→ Bedrock / Vertex / Foundry（Opus 4.7 / 4.8）へ。
- **安全性強化**:
  - 明示的に指示していない破壊的 git コマンドをブロック。
  - そのセッションでエージェントが作っていないコミットへの `git commit --amend` をブロック。
  - 指定外スタックへの `terraform / pulumi / cdk destroy` をブロック。
  - **Hard deny rules**: allow 例外に関係なく無条件にアクションをブロック。
  - `acceptEdits` モードでも、コード実行され得るファイル書き込みの前にプロンプトを出す（safer automatic edits）。

### 2.4 プラグイン / MCP / Skills

- **プラグイン**は skills / subagents / commands / hooks / MCP定義を束ねたバージョン管理バンドル。`/plugin` 1コマンドで一括導入。
- `.zip` アーカイブ・URL からのプラグイン読み込みに対応（`--plugin-dir` が `.zip` を受理、`--plugin-url` でアーカイブ取得）。
- `/plugin list` でインストール済みプラグインをインラインに表示。
- **Skills とスラッシュコマンドが統合**。`.claude/commands/` も動くが、推奨は `.claude/skills/`。各 skill に `/slash-command` インターフェースが付く。
- **セキュリティ**: プラグイン由来のサブエージェントは `hooks / mcpServers / permissionMode` の frontmatter をサポートしない（安全上の制約）。
- **security-guidance プラグイン**: Claude の変更を作業中に脆弱性レビュー。

### 2.5 新コマンド / 機能のハイライト

| コマンド / 機能 | 内容 |
|----------------|------|
| `/cd` | プロンプトキャッシュを再構築せずに、会話中に作業ディレクトリを移動。 |
| `--safe-mode` | 全カスタマイズを無効化して起動（トラブルシュート用）。 |
| `/code-review` | 正しさのバグを報告。 |
| `/ultrareview`（`claude ultrareview`） | クラウド上でバグハント・エージェントの「艦隊」が走り、結果がCLI/Desktopに戻る。CI/スクリプトでも利用可。 |
| `/usage` | プラン上限を skill / subagent / plugin / MCPサーバー別に内訳表示。 |
| `/goal` | 完了条件が満たされるまでターンをまたいで作業継続。 |
| **Artifacts** | セッション作業をライブで共有可能なWebページ化（PRウォークスルー / インシデントページ / ダッシュボード等）。org内限定共有・バージョン履歴がベータ。 |
| **Computer use（研究プレビュー）** | CLIからネイティブアプリを開き、UIをクリックし、変更を検証。GUIでしか確認できない作業のループを閉じる用途。 |
| **Monitor ツール** | バックグラウンドイベントを会話にストリーム。ログを tail してライブに反応。 |
| **Windows強化** | Git for Windows 不要に。Bashが無い場合はPowerShellをシェルツールとして使用。 |

---

## 3. OpenAI Codex の技術トピック

### 3.1 モデル / 全体の方向性

- **GPT-5.3-Codex** により、Codex は「コードを書く」段階を超え、**コードをツールとして使ってコンピュータを操作し、作業を端から端まで完遂する**段階へ。
- 2026-04 の **GPT-5.5** ローンチ時点で **週あたり約400万人の開発者**が利用（3月時点で週間200万 → 急拡大）。
- 位置づけは **「リポジトリを編集するコーディングエージェント」→「長時間エンジニアリング作業のためのエージェント・ワークスペース」**。

### 3.2 Computer Use（コンピュータ操作）

- **バックグラウンドのコンピュータ操作**で、Codex が自分のカーソルで見て・クリックして・タイプし、PC上の全アプリを利用可能。
- **複数エージェントが Mac 上で並列**に作業でき、ユーザー自身の他アプリ作業を妨げない。
- Computer Use / Chrome拡張 / Memories が **EEA・UK・スイスでも利用可能**に（地域拡大）。

### 3.3 プラグイン / MCP

- **90以上の追加プラグイン**を提供。skills + アプリ連携 + MCPサーバーを組み合わせたもの。
  例: Atlassian Rovo / CircleCI / CodeRabbit / GitLab Issues など。
- **stdio MCPサーバーを executor プラグインから起動**可能に（プラグイン固有のstdioサーバー）。
- リモートプラグインを **OpenAI Curated / Workspace** セクションに整理。マーケットプレイスのフィルタリング改善。

### 3.4 直近のチェンジログ（2026年6月）

| 日付 | リリース | 主な内容 |
|------|----------|----------|
| 2026-06-22 | **Codex CLI 0.142.0** | トークン予算トラッキングの設定化、リモートプラグインのCurated/Workspace整理、UTC対応のスケジュール通知、サーバー承認URLに限定する **indexed web-search モード**、スレッド/ターン単位の**マルチエージェント委譲制御**。 |
| 2026-06-18 | **Codex CLI 0.141.0** | 暗号化リモート実行のための **Noise relay チャネル**、クロスプラットフォームの作業ディレクトリ保持、executorプラグインからのstdio MCP起動、app-serverクライアントのスレッド一覧・レート制限リセット管理。 |
| 2026-06-18 | **Codex App 26.616** | macOS向け **Record & Replay**、ローカル⇄リモートホスト間のスレッドハンドオフ、一括自動化アクション、Browser Useの可視タブ・ルーティング維持。 |
| 2026-06-15 | **ChatGPT iOS 1.2026.160** | ワークスペースのファイルブラウザ、ディレクトリピッカー、diff展開、MCP承認オプション、CodexメッセージのLaTeXレンダリング。 |

- **セキュリティ**: Noise protocol によるエンドツーエンド暗号化リモート接続。
- **その他**: per-host のパーソナリティ設定（Friendly / Pragmatic）、composer での goal 直接編集に対応（2026-06）。

---

## 4. ベンチマーク / 競合状況

### Terminal-Bench 2.1（2026-06-17）

| ツール構成 | スコア |
|-----------|--------|
| Codex + GPT-5.5 | **83.4%** |
| Claude Code + Fable 5 | **83.1%** |

→ 両者は誤差レベルでほぼ拮抗。

### 業界の大きな動き

- **GitHub Copilot が AI Credits ベース課金へ移行（2026-06-01）**: 一部のエージェントアクション・プレミアムモデル呼び出し・バックグラウンドタスク実行が、定額月額に含まれず**クレジットプール**から消費される方式に。
- **Cursor "Glass" 大規模リデザイン（2026-04-02）**: Agents Window、並列エージェント実行、Design Mode、マルチリポ対応。5月13日にクラウドエージェント環境を追加。
- その他、Devin / Windsurf / Warp / Atoms などプラットフォーム間の競争が激化。

---

## 5. 技術トレンドの要点（テイクアウェイ）

1. **委譲モデルへの移行** — 補完ではなく「Issue / テスト / マイグレーション / リファクタ」単位の委譲が主流に。
2. **並列マルチエージェント** — Claude の Dynamic Workflows（数百並列）、Codex のマルチエージェント委譲制御。スケールがコードベース規模に到達。
3. **コンピュータ操作の標準化** — 両ツールとも GUI を操作してループを閉じる Computer Use を実装。
4. **安全レイヤの成熟** — Auto mode / hard deny rules（Claude）、Noise暗号化・承認URL限定 web-search（Codex）など、自律実行のガードレールが製品化。
5. **プラグイン + MCP がエコシステムの中心** — skills / subagents / hooks / MCP をバンドル化して配布する形が両陣営で定着。
6. **課金モデルの変化** — クレジットベース課金（Copilot）、fast mode の MTok 課金（Claude Code）など、エージェント実行コストの可視化・従量化が進む。

---

## 参考リンク（Sources）

**Claude Code / Anthropic**
- [What's new — Claude Code Docs](https://code.claude.com/docs/en/whats-new)
- [Claude Code Updates by Anthropic — Releasebot](https://releasebot.io/updates/anthropic/claude-code)
- [Create custom subagents — Claude Code Docs](https://code.claude.com/docs/en/sub-agents)
- [Understanding Claude Code's Full Stack: MCP, Skills, Subagents, and Hooks — alexop.dev](https://alexop.dev/posts/understanding-claude-code-full-stack/)
- [Claude Code Agent Teams, Subagents, and MCP: The 2026 Playbook — Developers Digest](https://www.developersdigest.tech/blog/claude-code-agent-teams-subagents-2026)

**OpenAI Codex**
- [Changelog — Codex | OpenAI Developers](https://developers.openai.com/codex/changelog)
- [Introducing GPT-5.3-Codex | OpenAI](https://openai.com/index/introducing-gpt-5-3-codex/)
- [Codex for (almost) everything | OpenAI](https://openai.com/index/codex-for-almost-everything/)
- [Codex Changelog April 2026 — Developers Digest](https://www.developersdigest.tech/blog/codex-changelog-april-2026)

**ベンチマーク / 業界動向**
- [Best AI Coding Agents (June 2026): Scored Leaderboard — Morph](https://www.morphllm.com/best-ai-coding-agents-2026)
- [Top AI Coding Agents and Development Platforms in 2026 — MarkTechPost](https://www.marktechpost.com/2026/06/10/ai-coding-agents-development-platforms-2026/)
- [AI Coding Agents in 2026: A Practical Roadmap — CodePick](https://codepick.dev/en/guides/ai-coding-agents-2026-roadmap/)
