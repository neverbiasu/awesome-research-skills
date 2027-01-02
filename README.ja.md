# Awesome Research Skills [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Skills](https://img.shields.io/badge/skills-107-blue?style=flat) [![Last Commit](https://img.shields.io/github/last-commit/neverbiasu/awesome-research-skills?style=flat)](https://github.com/neverbiasu/awesome-research-skills/commits/main)

[English](README.md) · [简体中文](README.zh-CN.md) · 日本語 · [한국어](README.ko.md)

> 文献レビューから査読まで、学術研究の各段階を支援する Agent Skill です。

アイデア出し → 文献 → 研究デザイン → 手法と理論 → データ → 学習 → 図解 → 実験 → 統計 → 質的研究 → 解釈可能性 → 作図 → 執筆 → 査読

107 件のスキルを、1つずつ読んで選びました。どの項目も、「何か役に立つものが入っているかもしれないリポジトリ」ではなく、特定の `SKILL.md` ディレクトリ1つを指しています。対象は、研究者が自分の手で行う作業です。先行研究の調査、研究デザイン、手法の定式化、データの整備、実験の実行、統計分析、質的分析、図の作成、執筆、査読を扱います。研究全体を自動で回すパイプラインや、MLOps・デプロイ用のツールは対象外です。

すべての項目は、リポジトリと照らして内容を読み、ライセンス、最終コミット、実行に必要なもの（ネットワーク、認証情報、フック）を確認しています。テンプレートで量産されたものや放置されたものは載せていません。そのうち 46 件は、文書化した仕様に沿って手作業で手順をたどって確認しています。データは 2027-01-02 時点で GitHub と照合済みです。各項目が `static check` か `audited: <判定>` かは `index.json` に記録しており、定義は下の「各項目の確認方法」にあります。

項目名とリンクは英語版と同じです。説明文は翻訳で、内容に違いがある場合は[英語版](README.md)が正となります。

## 目次

- [研究の方向性探索とアイデア出し](#研究の方向性探索とアイデア出し)
- [文献レビュー](#文献レビュー)
- [研究デザインとプロトコル](#研究デザインとプロトコル)
- [手法の定式化と理論](#手法の定式化と理論)
- [データとアノテーション](#データとアノテーション)
- [モデルの学習とファインチューニング](#モデルの学習とファインチューニング)
- [図解と模式図](#図解と模式図)
- [実験管理と再現性](#実験管理と再現性)
- [統計分析](#統計分析)
- [質的研究と混合研究法](#質的研究と混合研究法)
- [解釈可能性](#解釈可能性)
- [論文品質の作図と可視化](#論文品質の作図と可視化)
- [執筆と投稿](#執筆と投稿)
- [査読と反論](#査読と反論)
- [各項目の確認方法](#各項目の確認方法)

## 研究の方向性探索とアイデア出し

*漠然とした関心を、定式化された検証可能な研究課題にします。*

- [Claude Scholar: Research Ideation](https://github.com/Galaxy-Dawn/claude-scholar/tree/HEAD/skills/research-ideation) - 5W1H のブレインストーミング、体系的な文献レビュー、多面的なギャップ分析、SMART な研究課題の定式化によって、研究プロジェクトの立ち上げを構造化します。

- [Creative Thinking for Research](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/HEAD/21-research-ideation/creative-thinking-for-research) - 組み合わせによる創造、類推的推論、制約の操作といった認知科学の創造性の技法を、研究の方向性の発想に応用します。

- [Hypothesis Generation](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/hypothesis-generation) - 競合する説明、識別的な予測、事前登録に準拠した分析を記述することで、観測結果をテスト可能な研究計画に変換します。ネットワークや認証情報を必要としない、バンドルされた標準ライブラリのスクリプトを使用します。

- [Nextpaper](https://github.com/rgbeast/nextpaper/tree/HEAD/nextpaper) - 論文や分野から未解決の理論的・計算的な研究課題を特定し、個別のレビューで新規性と科学的意義を確認します。

- [Scientific Brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/scientific-brainstorming) - アイデア出しとエビデンス評価および検証を分離し、独立した生成、明示的な仮定、敵対的レビュー、意思決定ログを用います。すべての出力を調査結果ではなく提案として扱います。

## 文献レビュー

*先行研究を探し、読み、統合し、引用を正確に保ちます。*

- [CCF Literature Monitor](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-literature-monitor) - arXiv、OpenReview、会議のフィードを監視し、指定した研究アイデアと重なる論文を見つけて、「問題なし・要調査・要フォロー」の行動指針を示します。

- [CNKI Skills](https://github.com/cookjohn/cnki-skills/tree/HEAD/skills/cnki-search) - Chrome DevTools によるブラウザ自動操作で、中国の主要な学術データベース CNKI を検索し、メタデータを抽出します。

- [Daily Paper Reader](https://github.com/huangkiki/dailypaper-skills/tree/HEAD/skills/paper-reader) `zh` - PDF、arXiv、Zotero の学術論文を読んで分析し、図、数式、概念リンクを含む構造化ノートを生成します。

- [Google Scholar Skills](https://github.com/cookjohn/gs-skills/tree/HEAD/skills/gs-search) - ブラウザ自動操作で Google Scholar を検索し、被引用数と全文リンクを含む構造化された結果を返します。

- [LitLLM](https://github.com/litllm/litllm/tree/HEAD/skill) - 論文の草稿から、順位付けした候補論文と関連研究セクションの要約を生成します。Semantic Scholar、arXiv、OpenAlex を対象に LLM によるディベート形式のランキングを行い、引用グラフをたどって範囲を広げます。

- [Nature Citation](https://github.com/Yuan1z0825/nature-skills/tree/HEAD/skills/nature-citation) - Nature Portfolio、AAAS Science、Cell Press の雑誌だけを日付で絞り込んで検索し、原稿の本文に引用を追加して、文献管理ソフト用のファイルを1つ書き出します。

- [Nature Paper Card](https://github.com/Yuan1z0825/nature-skills/tree/HEAD/skills/nature-paper-card) - 1本の科学論文の精読を、エビデンスに基づく16セクション固定の研究カードにまとめます。

- [Paper2Scroll](https://github.com/khuang9104/paper2scroll/tree/HEAD/skills/paper2scroll) - 研究論文を根拠付きの縦型インフォグラフィックに変換します。入力PDFごとにマップを1枚生成し、主張と根拠を表形式で整理したテーブルと、論文間の横断的シントーシス用のマップを出力します。

- [Surveying Literature](https://github.com/chgagne/claude-skills-research/tree/HEAD/surveying-literature) - 引用グラフを外側にたどり、草稿のトピックを独立に検索することで、草稿が見落としている可能性のある関連研究を見つけます。各候補を、新規性の主張をどの程度脅かすかで評価します。

- [Wenxian](https://github.com/njzjz/wenxian/tree/HEAD/skill) - CrossRef、PubMed、arXiv、Semantic Scholar、ChemRxiv に問い合わせ、DOI、PMID、arXiv ID、論文タイトルから BibTeX エントリを生成します。

## 研究デザインとプロトコル

*データを集める前に、何をどう測るかを決めます。プロトコル、倫理審査、事前登録、サンプリング、測定用具の設計が対象です。*

- [Conjoint Experiment Designer](https://github.com/scdenney/open-science-skills/tree/HEAD/plugin/skills/conjoint-design) - コンジョイント調査実験を計画します。属性の構成、無作為化と直交性、検出力の計算、AMCE/AMIE の推定を扱います。

- [Experimental Design](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/experimental-design) - データ収集の前に研究を計画します。無作為化、ブロック化、要因計画とクロスオーバー計画、クラスターデザインや適応的デザインを扱います。

- [Fieldwork Methods](https://github.com/MattArtzAnthro/AI-Anthropology-Toolkit/tree/HEAD/skills/fieldwork-methods) - 質的データ収集の道具と手順を設計します。インタビューガイド、フォーカスグループガイド、観察プロトコル、フィールドノートのテンプレート、サンプリング戦略が対象です。

- [IRB Protocol](https://github.com/MattArtzAnthro/AI-Anthropology-Toolkit/tree/HEAD/skills/irb-protocol) - 質的研究の IRB・倫理審査プロトコルを作成、改訂、評価します。Common Rule における免除・迅速・本審査の判定、プロトコル本文、データセキュリティ計画を扱います。

- [Medical Study Design Review](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/design-study) - 医学研究のコホートの論理、比較対照の選択、検証戦略をレビューし、分析を始める前にリークと妥当性のリスクを洗い出します。

- [Power Analysis](https://github.com/pedrohcgs/claude-code-my-workflow/tree/HEAD/.claude/skills/power-analysis) - 検出力、必要なサンプルサイズ、最小検出可能効果を計算します。クラスターを含む2群 RCT、多群デザイン、標準的でないデザインのシミュレーションによる検出力に対応し、登録にそのまま使える検出力のセクションを作成します。

- [Research Question Audit](https://github.com/isshikiayane/research-workflow-skills/tree/HEAD/research-question-audit) - 計画、実験、データセット、主張が、確定済みの研究課題とプロトコルに沿っているかを確認します。ずれが見つかっても、基準となる文書を黙って書き換えることはしません。

- [Survey Instrument Designer](https://github.com/scdenney/open-science-skills/tree/HEAD/plugin/skills/survey-design) - 公刊された社会科学の方法論に照らして、調査票の質問文、回答尺度、質問の流れを起草し、批評します。測定バイアスを減らすことが目的です。

## 手法の定式化と理論

*アイデアを明示的な手法にします。主張の定式化、導出の確認、証明の作成と検証が対象です。*

- [Derivation Verify](https://github.com/fkguo/nullius/tree/HEAD/skills/derivation-verify) - 数式、推定量、恒等式、上下界を少なくとも2回独立に導出し直し、数学的同値性で結果をまとめ、一致と外れ値を記録した検証マトリクスを出力します。

- [Formula Derivation](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/HEAD/skills/formula-derivation) - 散在する数式や理論メモを、仮定を明示した一貫した導出にまとめます。メモだけでは導出を支えられない場合は、その理由を説明するブロッカーレポートを出します。

- [Lean 4 Theorem Proving](https://github.com/cameronfreer/lean4-skills/tree/HEAD/plugins/lean4/skills/lean4) - Lean 4 と mathlib で数学的な命題を形式化して証明します。mathlib の既存の補題の検索、`sorry` の補完、公理の確認、反例の探索を行います。補助スクリプトと、セッションおよび Bash のフックは、スキルのディレクトリではなく外側のプラグインが提供します。

- [Numerical Check](https://github.com/flonat/flonat-research/tree/HEAD/skills/numerical-check) - 単調性、閾値、不等式、極限に関する主張について、パラメータ空間をランダムに探索して反例を探します。反例が見つからなくても、証明ではなく証拠として報告します。

- [Proof Writer](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/HEAD/skills/proof-writer) - 与えられた結果とその仮定から、定理、補題、命題の厳密な数学的証明を起草し、完成させます。

- [Symbolic Check](https://github.com/flonat/flonat-research/tree/HEAD/skills/symbolic-check) - 自分で書いた恒等式、導関数、極限、比較静学の符号、閉形式解を SymPy で証明または反証します。すべての記号について定義域の仮定を明示することを求めます。

- [Verifying Proofs](https://github.com/chgagne/claude-skills-research/tree/HEAD/verifying-proofs) - 論文の定理の証明、代数的な導出、上下界を一歩ずつ確認し、欠けている仮定や基底ケースの欠落を報告します。論文が記号の定義域を述べていない場合は、その手順を誤りとはせず、未検証として示します。

## データとアノテーション

*研究に使うデータの入手、ラベル付け、整備、監査を扱います。*

- [Dataset Codebook Generator](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/generate-codebook) - テーブル形式のデータセットの全変数をプロファイル化し、Markdown と JSON でコードブックを生成します。意味不明なコード値は推測せず、辞書照会用の一覧として列挙します。

- [Dataset Discovery](https://github.com/OpenLAIR/dr-claw/tree/HEAD/skills/dataset-discovery) - Hugging Face Hub、OpenML、GitHub、論文の相互参照から、指定した研究タスクに合うデータセットを検索し、順位付けして重複を除いた一覧を返します。

- [Dataset Version Manifest](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/version-dataset) - データセットの決定論的なコンテンツハッシュマニフェストを構築し、後日のコピーに対する検証を行います。不一致がある場合、変更された正確なファイルと列を報告します。

- [Geospatial Data QC](https://github.com/isshikiayane/research-workflow-skills/tree/HEAD/geospatial-data-qc) - 分析の前に、ラスター、ベクター、ポイント、リモートセンシングのデータセットを品質チェックします。座標参照系、測地系、グリッドの整合、解像度、nodata、ジオメトリの妥当性、空間結合の多重度を確認します。

- [gget](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/gget) - 単一のインターフェースでゲノム・生物医学データベースを検索し、遺伝子レコード、配列、アラインメント、AlphaFold 構造、発現、疾患との関連を取得します。検索を再現できるよう、ツールのバージョンを固定します。

- [RDKit Cheminformatics](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/rdkit) - 分子構造を解析して正規化し、記述子、フィンガープリント、部分構造マッチ、反応、2D または 3D 座標を計算します。ケモインフォマティクス向けです。

## モデルの学習とファインチューニング

*単一 GPU でのファインチューニングから分散学習まで、モデルの学習と適応を扱います。*

- [PhD Skills: Launch](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/launch) - 長時間かかる機械学習の学習ジョブについて、起動前のチェックリストを実行し、設定、パス、監視の誤りを起動前に見つけます。

- [PufferLib](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/pufferlib) - 高スループットな強化学習ライブラリの環境、ベクトル化、方策、学習、評価、チェックポイントの確認について、バージョンを踏まえた指針を提供します。

- [PyTorch Geometric](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/torch-geometric) - PyG でのグラフニューラルネットワーク開発を導きます。ノード・リンク・グラフ分類、メッセージパッシング型アーキテクチャ（GCN、GAT、GraphSAGE、GIN）、異種グラフ、近傍サンプリングを扱います。

- [Train Sentence Transformers](https://github.com/huggingface/skills/tree/HEAD/skills/train-sentence-transformers) - sentence-transformers ライブラリで、バイエンコーダ、クロスエンコーダ、SPLADE のスパース埋め込みモデルを学習させます。

## 図解と模式図

*アーキテクチャ図、パイプライン図、概念図など、論文に載せる描いた図です。データから描くグラフとは区別します。*

- [Biomedical Mechanism Figures](https://github.com/yiyanli123/biorender-mechanism-figures-skill/tree/HEAD/biorender-mechanism-figures) - パスウェイ図、シグナル伝達図、グラフィカルアブストラクトをメカニズム優先で設計し、ベクター形式または 300〜600 DPI の印刷出力を想定した画像モデル用プロンプトを作成します。

- [Draw.io Reconstruction](https://github.com/HKUSTDial/Supervisor-Skills/tree/HEAD/others/drawio-reconstruction) - 図、グラフ、アーキテクチャ図の参照画像を、編集可能な Draw.io ファイルとして再構成します。編集のしやすさよりも元画像への視覚的な忠実さを優先します。

- [OpenTikZ](https://github.com/opentikz/opentikz/tree/HEAD/skills/using-opentikz) - コピーして使えるアイコンと編集可能なテンプレートのライブラリから、TikZ の図を探して編集し、検証します。ニューラルネットワークのアーキテクチャ、エンコーダ・デコーダ図、学習パイプライン、システムブロック図が対象です。

- [PaperBanana](https://github.com/dwzhu-pku/PaperBanana/tree/HEAD/skill) - 論文の手法の説明と図のキャプションから、掲載品質の学術的な模式図やパイプライン図を生成します。マルチエージェントのパイプライン（Retriever、Planner、Stylist、Visualizer、Critic）が連携し、NeurIPS、ICML、ACL などの会議を想定しています。

- [Scientific Schematics](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/scientific-schematics) - AI 画像モデルで掲載品質の科学的な模式図を作成し、反復的に改善します。別途行う品質レビューの点数が閾値を下回った場合にのみ再生成します。ニューラルネットワークのアーキテクチャ、システム図、フローチャート、生物学的パスウェイを得意とします。

## 実験管理と再現性

*実験を実行し、何が起きたかを記録し、他の人が結果を再現できるようにします。*

- [AION Forecast Audit](https://github.com/ztxtech/aion/tree/HEAD/skills/ztxtech-aion-forecast-audit) - 2つの予測バックテストが同一の起点とターゲットをスコアリングしたかを照合し、共有行を1つの評価者で再計算して誤差を再算出します。ホライズン別のカバレッジを報告します。

- [Benchmark Research Skill](https://github.com/eternalwavee/benchmark-research-skill) - ある研究分野の論文を調査し、よく使われるベンチマーク、データセット、指標、評価プロトコルを抽出します。単一の論文からの抽出にも対応します。

- [Bulk RNA-seq Pipeline](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/bulk-rnaseq) - バルク RNA-seq のリードを、品質管理、トリミング、アラインメント、定量を経て遺伝子レベルのカウント行列にします。発現変動解析の前に、実験デザインとストランド情報を確認します。

- [CCF Experiment Designer](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-experiment-designer) - CCF ランクの会議・論文誌向け論文のエビデンス一式を設計します。データセット、ベースライン、指標、アブレーションを扱います。

- [Claim Audit](https://github.com/DeepNeuron/open-recursion/tree/HEAD/skills/claim-audit) - 報告されたベンチマークの向上を試行回数と欠損結果と突き合わせ、独立したレプリケーションを主張する根拠となるエビデンスを特定します。

- [Data Leakage Audit](https://github.com/isshikiayane/research-workflow-skills/tree/HEAD/data-leakage-audit) - 機械学習パイプラインを監査し、学習・テスト間の汚染、時間的・空間的リーク、目的変数や代理変数のリーク、前処理リーク、評価の汚染を調べ、各指摘を重大度で分類します。

- [FEM/CAE Governance](https://github.com/test1card/femis-skill) - Ansys、Abaqus、Nastran、OpenFOAM、COMSOL における有限要素解析・CAE 解析の主張を統制します。理想化のレビュー、GCI によるメッシュ非依存性の確認、検証と妥当性確認、人による承認ゲートを必須にします。

- [Materials Ontology Explorer](https://github.com/HeshamFS/materials-simulation-skills/tree/HEAD/skills/ontology/ontology-explorer) - 計算材料データのために CMSO と ASMO の正規のオントロジー用語を特定します。関係を主張する前に、クラス階層とプロパティの定義域・値域を確認します。

- [Paper2Code](https://github.com/PrathamLearnsToCode/paper2code/tree/HEAD/skills/paper2code) - arXiv の論文を、引用箇所に紐づいた Python 実装に変換します。各モジュールに、それが実装する論文のセクションを付記し、曖昧な点は推測せずに明示します。

- [PaperOrchestra: Agent Research Aggregator](https://github.com/Ar9av/PaperOrchestra/tree/HEAD/skills/agent-research-aggregator) - AI コーディングエージェントのキャッシュディレクトリを走査し、数値の実験結果を構造化された形式で抽出します。

- [PhD Skills: Debug](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/debug) - 「行動の前に証拠」を原則とする5段階の手順で、失敗した機械学習の実験を診断します。プロセスの状態、GPU、ディスク、ログ、チェックポイントを確認します。

- [PhD Skills: Reproduce](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/reproduce) - arXiv の URL から測定可能な再現実行まで、7つの段階で進めます。コード、ハイパーパラメータ、非公開データセットが欠けている場合は、公開されている代替手段で対処します。

- [Prepare Artifacts](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/tree/HEAD/skills/prepare-artifacts) - artifact evaluation への提出に向けて、研究のコードとデータをまとめます。README と付録、ダブルブラインド査読のための匿名化、ACM バッジの体系、Zenodo や Software Heritage でのアーカイブ用 DOI の指針を扱い、会議の最新の規則と照らして確認します。

- [Running Cluster Experiments](https://github.com/chgagne/claude-skills-research/tree/HEAD/running-cluster-experiments) - Slurm クラスター上で多数のジョブからなる実験を進める方法を扱います。実行時間の見積もり、ジョブとジョブ配列の組み方、投入の順序、何も出力しなかった実行や気づかないうちに誤った設定を使った実行の診断が対象です。

- [Verify Results](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/tree/HEAD/skills/verify-results) - 著者自身のローカルのコードが出力する指標が、論文に記載された表や主張と、指定した許容誤差の範囲で今も一致しているかを監査します。数値の不一致と再現の失敗は分けて報告します。

## 統計分析

*分析を選んで実行します。回帰、因果推論、調査ウェイト、メタ分析、ベイズモデリングが対象です。*

- [AER Identification](https://github.com/brycewang-stanford/AER-Skills/tree/HEAD/skills/aer-identification) - 実証経済学の因果識別戦略を選び、頑健性を検証します。対象は時期のずれた差の差分析、弱操作変数に頑健な操作変数法、回帰不連続、合成コントロール、シフトシェア設計です。

- [Complex Survey Analysis (Python)](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/svy) - Python で複雑な標本調査データを分析します。層、一次抽出単位、ウェイトの処理、分散推定、調査加重 GLM に対応し、NHANES、CPS、DHS などのデータセットで使えます。

- [Fixest](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/fixest) - R で高次元固定効果モデルを推定します。多元固定効果、操作変数推定、TWFE と Sun-Abraham の差の差分析、クラスター頑健または不均一分散頑健な標準誤差に対応します。

- [Guided Statistical Analysis](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/statistical-analysis) - 統計的検定を選び、その前提を確認し、効果量を計算して、結果を APA 形式で報告します。t 検定、分散分析、回帰、ベイズ的な代替手法に対応します。

- [Medical Statistical Analysis](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/analyze-stats) - 診断精度、一致度、生存、傾向スコア、調査加重の分析のために、再現可能な Python または R のコードを生成します。データファイルを読む前に、保護対象の健康情報が含まれていないか確認します。

- [Meta-Analysis & Systematic Review](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/meta-analysis) - PROSPERO へのプロトコル登録とバイアスリスク評価から、統計的統合、PRISMA に準拠した報告までのメタ分析パイプラインを実行します。

- [Network Meta-Analysis Pipeline](https://github.com/xinglongMedical/nma-research-skill) `zh` - PICO から原稿の骨子までのネットワークメタ分析を実行します。検索の実行、2つのモデルによるスクリーニング、データ抽出、バイアスリスク評価、R での頻度論的・ベイズ的統合、GRADE 評価、PRISMA-NMA 報告を含み、人による必須の判断ゲートが5つと監査ログがあります。

- [PyMC Bayesian Modeling](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/pymc) - PyMC でベイズ階層モデルを構築、推定、検証します。MCMC サンプリング、変分推論、事後予測チェックを扱います。

- [Survey Weighting](https://github.com/questionpunk/research-skills/tree/HEAD/skills/survey-weighting) - 既知の母集団目標から回答者のウェイトを構築し、個別マージンへのレインキングまたは結合表へのセルウェイトングを実行し、デザイン効果、Kish実効サンプルサイズ、およびウェイト付与前後の推定値を報告します。

## 質的研究と混合研究法

*インタビュー、フィールドワーク、コーディングしたテキストを扱います。主題分析、グラウンデッド・セオリー、エスノグラフィー、コーダー間信頼性が対象です。*

- [AlterLab Qualitative Methods](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills/tree/HEAD/skills/research-tools/alterlab-qualitative-methods) - 主題分析、グラウンデッド・セオリー、解釈的現象学的分析、エスノグラフィー、事例研究の5つの伝統にわたる質的研究の設計と分析を扱い、信用性の基準も示します。

- [Analytic Memo Writing](https://github.com/smirik/psy-qm-skills/tree/HEAD/skills/memo-write) - コーディング済みの単位に基づいて、省察、比較、統合、意思決定のメモを組み立てて索引化します。研究者の解釈は機械の監査ログと分けて保持します。

- [Methodological Rules & Saturation](https://github.com/linxule/interpretive-orchestration/tree/HEAD/plugin/skills/methodological-rules) - 多面的な理論的飽和を追跡し、研究段階に応じた方法論上の分離ルールを生成して、ルールの変更と上書きを省察ジャーナルに記録します。

- [Mixed Methods Instrument Design](https://github.com/Lambenthan/mixed-methods-instrument-design) `zh` - 検証済みの研究質問から質問項目への対応マトリックスを通じて整合性を確保し、調査票とインタビューガイドを設計します。

- [Qualitative Analysis](https://github.com/MattArtzAnthro/AI-Anthropology-Toolkit/tree/HEAD/skills/qualitative-analysis) - 質的データをコーディングしてコードブックを作成します。演繹的・帰納的・混合コーディング、コード頻度、共起分析、コーダー間信頼性に対応します。

- [Scholar Qualitative Toolkit](https://github.com/joshzyj/open-scholar-skill/tree/HEAD/.claude/skills/scholar-qual) - グラウンデッド・セオリー、省察的主題分析、内容分析を、コードブックの作成とコーダー間信頼性の確認とともに実行します。NVivo、ATLAS.ti、Dedoose、MAXQDA の形式に書き出せます。

## 解釈可能性

*学習済みモデルの中を見て何を計算しているかを調べ、個々の予測を説明します。*

- [Interp CLI](https://github.com/azrabano23/interp) - バンドルされた CLI を通じて GPT-2 クラスのモデルで、logit lens、直接 logit 帰属解析、アクティベーションパッチング、induction-head チェック、SAE 特徴量検索、steering を実行します。この CLI のテストは、公開されている回路結果を固定（pin）しています。

- [Mechanism Skills](https://github.com/zjunlp/Mechanist/tree/HEAD/skills/mechanism-methods) - メカニズムに関する質問を、各手法ファミリーが用いるシグナルに基づき11の手法ファミリーの一つにルーティングし、実行前に該当ファミリーとサブメソッドのファイルを読むことを必須とします。各ファミリーについてコスト、利点、制限を明記します。

- [SHAP](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/shap) - ゲーム理論に基づく特徴量の寄与度で機械学習の予測を説明し、監査します。explainer と masker の選択、寄与度の計算と検証、多出力の説明、局所・大域の可視化を扱います。

## 論文品質の作図と可視化

*結果から描くグラフを、ジャーナルや会議が求める水準で作成します。*

- [Figures4Papers](https://github.com/ChenLiu-1996/figures4papers/tree/HEAD/scientific-figure-making) - 棒グラフ、推移図、散布図、ヒートマップ、複数パネルのレイアウトなど、そのまま掲載できる Matplotlib の図を固定の統一スタイルで作成します。AI 系の会議・論文誌への投稿に向けた印刷・ベクター出力の慣行に従います。

- [Map Research Sites](https://github.com/Revonia-gh/evidence-first-research-skills/tree/HEAD/.agents/skills/map-research-sites) - 表形式の経度・緯度データを検証し、再現可能な SVG の調査地点地図を描画します。行ごとに公開、概略化、制限のいずれかの公開方針を適用し、座標を丸めます。

- [mpltweak](https://github.com/shdbl/mpltweak/tree/HEAD/skills/mpltweak) - matplotlib のサブプロットレイアウトをドラッグで調整し（PowerPoint のスライドのような操作）、ユーザーの確認後にその数値のみをユーザーのスクリプトに書き戻します。

- [Nature Figure](https://github.com/Yuan1z0825/nature-skills/tree/HEAD/skills/nature-figure) - Python または R で、インパクトの高い雑誌向けの投稿品質の科学的な図を作成、修正、監査します。複数パネルと、ジャーナルの要件に合った書き出しに対応します。

- [Nature Paper Skills: Figure Planner](https://github.com/boom5426/nature-paper-skills/tree/HEAD/skills/core/figure-planner) - 原稿の図の構成を計画し、監査します。1つの図に1つの主張という原則を徹底し、各パネルに役割を割り当て、図の説明文や結果の本文を書く前に本文か補足資料かを決めます。

- [PaperOrchestra: Plotting Agent](https://github.com/Ar9av/PaperOrchestra/tree/HEAD/skills/plotting-agent) - 実験データとアウトラインから、学術論文用の掲載品質の図と概念図を生成します。視覚言語モデルによる批評を使った改善は任意です。

## 執筆と投稿

*原稿を起草し、投稿できる状態にします。構成、書式、投稿先への適合、提出前のセルフチェックが対象です。*

- [Camera Ready](https://github.com/aalquwayfili/camera-ready-skills/tree/HEAD/skills/camera-ready) - 提出前に論文を対象会場最新著者ガイドラインに合わせて点検し、提出を妨げている事項、修正が必要な事項、細部調整事項を報告しますが、主張や数値の編集は行いません。

- [CCF Paper Writer](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-paper-writer) - CCF ランクの会議・論文誌向けに論文の本文を計画、起草、改訂し、投稿先に合わせて調整します。ユーザー自身のアイデアの範囲とエビデンスは変えません。

- [claimcite](https://github.com/wasabihu/claimcite/tree/HEAD/skills/claimcite) - DOI、PMID、arXiv ID、リトラクション、BibTeX/LaTeX 参照、逐語引用を公式レジストリ（doi.org、PubMed、Crossref、OpenAlex、PMC/Europe PMC）と照合して検証し、実行時に依存関係をゼロに保ちます。

- [Conference Poster Builder](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/pptx-posters) - 著者が承認したローカルの内容から、編集可能な学会ポスターを作成します。実寸、印刷上の制約、アクセシビリティ、素材の出所、書き出しの準備状況を確認します。

- [DOCX Skill for Chinese Papers](https://github.com/gostyan/docx-skill-4-cn-paper/tree/HEAD/docx-editor-cn) - 三線表や独立数式など、中国語の学術文書の書式慣行に沿って .docx ファイルを作成、編集します。

- [Econ Writing Skill](https://github.com/hanlulong/econ-writing-skill/tree/HEAD/skills/econ-write) - 50以上のスタイルガイドにある経済学の文章作法を実行可能なルールにまとめ、経済学論文の起草と改訂に使えるようにします。

- [Journal Adapt Writing Skill](https://github.com/wantongc/journal-adapt-writing-skill/tree/HEAD/skill) - 参照コーパスを分析し、原稿をセクションごとに改訂することで、学術原稿を投稿先ジャーナルの文章の慣行に合わせます。

- [Journal Atlas](https://github.com/Zaious/journal-atlas/tree/HEAD/skills/journal-atlas) - 論文の記述に基づき、掲載誌・会議を推奨します。各会場ごとのページ制限、掲載料、AI利用ルール、査読の実態を収録したレコードと、情報源または不足部分を明示します。

- [LaTeX Thesis (Chinese)](https://github.com/bahayonghang/academic-writing-skills/tree/HEAD/academic-writing-skills/latex-thesis-zh) `zh` - 中国語の LaTeX 学位論文に取り組む大学院生を支援します。コンパイルの診断、GB/T 7714 の参考文献書式、構成のレビュー、ブラインド審査向けの匿名化を扱います。

- [Nature Paper Skills: Submission Audit](https://github.com/boom5426/nature-paper-skills/tree/HEAD/skills/core/submission-audit) - 投稿または再投稿の前に、原稿の最終段階の事前点検を行います。主張、図、図の説明文、方法、補足資料を、投稿先の要件と突き合わせて確認します。

- [Paper Proof](https://github.com/zch6a/paper-proof/tree/HEAD/plugin/skills/paper-proof) - LaTeX論文の提出前にチェックします。Crossref、OpenAlex、Semantic Scholar、arXivで参考文献を照会し、太字の数値、主張された向上度、要約の数値を表と照合し、各発見箇所についてファイル名と行番号を特定します。

- [PaperOrchestra: Outline Agent](https://github.com/Ar9av/PaperOrchestra/tree/HEAD/skills/outline-agent) - 生の研究資料を、作図計画、文献検索計画、セクション計画を含む構造化されたアウトラインに変換します。学術論文の執筆向けです。

- [PhD Skills: Paper Check](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/paper-check) - 提出前に論文をコード・結果・引用と照合し、数値、用語、数式とコードの整合性、BibTeX を確認して、コードのオープンソース公開用に整えます。

- [Post-Publication Corrector](https://github.com/yaotingsun/academic-publishing-skills/tree/HEAD/plugins/post-publication-corrector/skills/post-publication-corrector) - 出版済みの論文で確認された誤りを、著者訂正（corrigendum）、出版社訂正（erratum）、懸念表明、撤回のいずれかに分類し、共著者への通知、編集者への依頼、公開する告知を起草します。

- [Research Paper Writing Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills/tree/HEAD/research-paper-writing) - ML/CV/NLP 論文の改訂を導きます。段落単位の明確さの確認、リバースアウトライン、トピックセンテンスの整理、主張とエビデンスの対応の監査を行います。

- [Typst Paper](https://github.com/bahayonghang/academic-writing-skills/tree/HEAD/academic-writing-skills/typst-paper) - 既存の Typst 原稿について、コンパイル、投稿先の書式、文法、参考文献、投稿準備の確認を支援します。

## 査読と反論

*投稿のもう一方の側面です。他者の原稿の査読と、自分の原稿への査読コメントへの回答を扱います。*

- [Academic Paper Reviewer](https://github.com/Imbad0202/academic-research-skills/tree/HEAD/academic-paper-reviewer) - 分野別の査読者ペルソナ5名による国際ジャーナルの査読パネルを模擬し、構造化された編集判定と改訂ロードマップを出力します。

- [Anti-Autoresearch](https://github.com/wanshuiyin/Anti-Autoresearch/tree/HEAD/workflows/anti-autoresearch) - 査読者の立場から論文の研究公正性を検証します。原文の該当箇所に紐づく証拠台帳を作り、複数モデルの監査器で引用、実験、一貫性、ベースライン比較の捏造を調べ、人間の査読者向けに決定的な判定を算出します。

- [CCF Paper Reviewer](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-paper-reviewer) - CCF または投稿先の基準に沿って、新規性、妥当性、エビデンス、文章の質、書式の遵守の観点から原稿を査読し、査読者とエリアチェアのパネルを模擬します。

- [Econ Paper Review](https://github.com/hanlulong/econ-paper-review-skill/tree/HEAD/econ-review) - 経済学論文に対して査読者水準のレポートを作成します。識別戦略、統計的推論、表、数式、参考文献を確認し、指摘事項の台帳と優先順位付きの改訂計画を出力します。

- [Medical Manuscript Peer Review](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/peer-review) - ジャーナルの形式に従い、他の著者の原稿に対する構造化された審読報告書を作成します。スクリプトによるゲートが、推薦を著者向けコメントに含めないよう保ちます。

- [Paper Lifecycle: Review & Revision](https://github.com/M1n-n9/paper-lifecycle/tree/HEAD/review-revision) - 学術原稿のための構造化されたレビューと改訂のワークフローです。作業量に応じた6つの動作モードがあります。

- [Rebuttal Skill](https://github.com/TobiasLee/Rebuttal-Skill) - レビュアーのコメントを分類し、優先度に応じて反論実験を計画します。場（ジャーナル）の生成 AI ポリシーを確認した後、欠落した証拠のためのプレースホルダーを含む回答資料を準備します。

## 各項目の確認方法

これはキュレーションしたリストであり、認証ではありません。各項目は、人が `SKILL.md` を読んだうえで選んでいます。説明文はそのスキルが何をするかを述べたもので、あなたの課題に対して最初から最後まで実行した結果の報告ではありません。実行可能なエンドツーエンドのテストを行ったと主張する項目は1つもありません。実際に行っていないからです。`SKILL.md` が英語以外で書かれている項目には、名前の横に言語タグを付けています。

**確認は2段階です。** `static check`（107 件中 61 件）は、パス、ライセンス、コミット日、必要な権限や環境を実際のリポジトリで確認し、`SKILL.md` を読んだことを意味します。`audited`（107 件中 46 件）は、それに加えて、文書化した監査仕様に沿ってスキル自身の指示を同梱ファイルと照らしながら手順どおりにたどり、次のいずれかの判定を得たことを意味します。`works`、`works with caveats`（目的は果たせるが、事前に知っておくべき条件がある）、`unverifiable`（認証情報、有料アクセス、ハードウェアがないと評価できない）。監査の結果、読むかぎりは良さそうでも作者本人以外には動かせない項目を削除してきました。

**ライセンス、スター数、権限や環境のフラグ、項目ごとの確認状況は、このページの各行ではなく、機械可読のインデックスにあります。** [`index.json`](index.json) と [`index.csv`](index.csv) で、このページと同じデータから生成しています。スキルのライセンス、ネットワーク・認証情報・フックが必要かどうか、正確な監査判定が気になる場合は、開く前にそこで調べてください。要点だけ述べると、スキル自身のフロントマターにある `license:` とリポジトリの LICENSE が食い違う場合は前者を優先します。`repo ★N` はその*リポジトリ*のスター数であり、スキル自体の評価ではありません。これらのスキルの 94% は他者のより大きなリポジトリの中にあるため、スター2万のモノレポにあるスキルでも、一度コミットされたきり誰にも使われていないことがあります。

すべての項目に対して行っている構造面の確認（中身があるか、テンプレートの量産品でないか、リポジトリを確認できるか）は分野によらず、このリストが保証するのはその部分です。臨床試験、質的コーディング、計量経済学などのスキルが*あなたの分野で方法論的に正しいか*は、ここに含まれるすべての分野についてキュレーターが判断できることではありません。各分野の項目は、専門家の審査を経たものではなく、自分で評価するための手がかりとして扱ってください。

## コントリビュート

[CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。翻訳版の README は英語版から生成しているため、手で編集しないでください。
