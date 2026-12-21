# Miniconda {#miniconda}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../80_miniconda/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


Conda は、パッケージと実行環境を管理するオープンソースのツールです。

Python のパッケージを管理する際に便利です。

# ダウンロード {#download}

!!! warning
    Conda はパッケージと環境を管理します。Miniconda と Anaconda Distribution は別々のインストーラーです。パッケージ、チャネル、リポジトリサービスによって利用条件が異なる場合があります。利用目的に応じて、[最新の利用規約](https://www.anaconda.com/legal/terms/terms-of-service)と所属機関の契約内容を確認してください。

インストール方法は以下のページを参照してください。
https://docs.anaconda.com/miniconda/install/#quick-command-line-install

例えば Linux x86-64 では、新しいインストール先を決めてから、インストーラーをダウンロードします。

```
# Download the installer separately from the installation directory
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O ~/miniconda.sh
```

# インストール {#install}

実行前にインストーラーのチェックサムを配布元の公開値と照合してください。以下では、Linux x86-64 の Bash で Miniconda を新規インストールします。バッチモードではシェルの初期化は自動で行われません。

```bash
bash ~/miniconda.sh -b -p ~/miniconda3
source ~/miniconda3/etc/profile.d/conda.sh
conda activate base
# Optional for future Bash sessions
conda init bash
```



正常に動作すると、プロンプトの先頭に `(base)` と表示され、基本環境が有効になっていることがわかります。
```
(base) [heyunye@gc019 ~]$
```

# 新しい環境で使うチャネルの選択 {#select-a-channel-for-a-new-environment}

```bash
conda create --override-channels -c conda-forge -n gwas python notebook jupyterlab ipykernel
conda activate gwas
```

# Conda ユーザーガイド {#conda-user-guide}

Conda の使い方は以下の入門ガイドを参照してください。
https://docs.conda.io/projects/conda/en/latest/user-guide/getting-started.html

## 初めての GWAS {#first-gwas}

Conda と Git をインストールし、まだ手元に教材がない場合は[リポジトリをクローン](83_git_and_github.md#clone-a-repository)してください。`environment.yml` がある `GWASTutorial` ディレクトリに移動します。ここがリポジトリのルートです。

基本の解析環境には PLINK 1.9 と PLINK 2 が含まれます。お使いの OS と CPU に対応するパッケージがあるか確認してください。バイナリが入手できない場合は、対応する Linux 環境を使うか、必要なバイナリを別途インストールします。

```bash
conda env create --file environment.yml
conda activate gwas-core
plink --version
plink2 --version
```

[サンプルデータ](01_Dataset.md#download)の準備から品質管理（QC）、主成分分析（PCA）、関連解析まで、`gwas-core` を有効にしておきます。新しいシェルを開いたら、再度 `conda activate gwas-core` を実行してください。作業を終えたら `conda deactivate` で環境を終了します。

## 必要に応じて追加する環境 {#optional-environments}

追加の環境は必要なものだけ作成してください。R 環境には SuSiE が含まれます。TwoSampleMR はメンデルランダム化（MR）の章に従って別途インストールします。ポリジェニックリスクスコア（PRS）のノートブックでは Python 3.10 カーネルを使います。

```bash
conda env create --file environments/prs.yml
conda env create --file environments/r.yml
```

以下は、練習用の環境を別に作って使う例です。

```bash
#create a new python 3.9 virtual environment with the name "mypython39"
conda create -n mypython39 python=3.9

# activate the practice environment
conda activate mypython39
conda install pandas==1.5.2

# change back to base environment
conda deactivate

# list all packages in your current environment
conda list

# list all your current environments
conda env list
```

## 訂正履歴 {#correction}

- **2026-12-21 · A64** インストーラーの違い、リポジトリの利用規約、カーネルのインストールについて説明を分けました。
- **2026-12-21** 付属の環境定義ファイルを使った環境の作成と有効化の手順を示しました。
- **2026-12-21** 初めての GWAS では基本の解析環境を有効にしておくことを明記し、追加の環境を別に説明しました。
