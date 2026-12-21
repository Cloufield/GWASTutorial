# Jupyter Notebook {#jupyter-notebook}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../81_jupyter_notebook/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


Notebook と ipykernel は別途インストールが必要な場合があります。まず使用する環境を有効にし、チャネルを確認してから両方のパッケージをインストールし、動作を確認します。

```bash
conda install notebook jupyterlab ipykernel
jupyter lab --version
python -m jupyter --version
```


# 手元のコンピューターやリモートサーバーで Jupyter Notebook を使う {#using-jupyter-notebook-on-a-local-or-remote-server}
<img width="1417" alt="image" src="https://user-images.githubusercontent.com/40289485/161498444-da572340-5ffb-42be-b7c9-02f06c12097b.png">

---



## デフォルト設定を使う場合 {#using-the-default-configuration}

---


### 手元のコンピューター {#local-machine}

Anaconda の画面や他の統合開発環境（IDE）から起動できます。

ターミナルでは、次のコマンドを入力します。
```
jupyter-lab --port 9000 &          
```

表示されたリンクをブラウザーで開きます。
```
http://localhost:9000/lab?token=???
http://127.0.0.1:9000/lab?token=???
```

---



### リモートサーバー {#remote-server}

リモートサーバーのコマンドラインで、ポート番号を指定して起動します。
```
jupyter-lab --ip 0.0.0.0 --port 9000 --no-browser &
```
先ほどと同じ形式のアドレスが表示されます。

次に、手元のコンピューターで SSH を使ってポート転送を設定します。
```
ssh -NfL localhost:9000:localhost:9000 user@host
```
`localhost:9000:localhost:9000` は `localmachine:localport:remotemachine:remotehost` の順に、手元のホスト、手元のポート、接続先から見たホスト、転送先のポートを指定しています。`user@host` はリモートサーバーのユーザー ID とアドレスです。

設定が終わったら、先ほどのアドレスをブラウザーで開きます。

---





## 設定をカスタマイズする場合 {#using-customized-configuration}

次の手順で設定します。

- [設定ファイルを作成する](#create-the-configuration-file)
- [ポート番号を追加する](#add-the-port-information)
- [リモートホストで Jupyter Notebook サーバーを起動する](#run-jupyter-notebook-server-on-remote-host)
- [手元のコンピューターから SSH トンネルでリモートサーバーに接続する](#use-ssh-tunnel-to-connect-to-the-remote-server-from-your-local-machine)
- [ブラウザーで Jupyter Notebook を使う](#use-jupyter-notebook-in-your-browser)

---


### 設定ファイルを作成する {#create-the-configuration-file}

Jupyter Notebook の設定ファイルがなければ作成します。
```
jupyter notebook --generate-config
```

通常は以下の場所に保存されます。
```
~/.jupyter/jupyter_notebook_config.py
```

設定ファイルの冒頭は次のようになっています。

```
head ~/.jupyter/jupyter_notebook_config.py
# Configuration file for jupyter-notebook.

#------------------------------------------------------------------------------
# Application(SingletonConfigurable) configuration
#------------------------------------------------------------------------------

## This is an application.
```

---


### ポート番号を追加する {#add-the-port-information}

設定ファイルに `c.NotebookApp.port =8889` と追記して保存します。
ポート番号は必要に応じて変更できます。
```
# Configuration file for jupyter-notebook.

c.NotebookApp.port = 8889

#------------------------------------------------------------------------------
# Application(SingletonConfigurable) configuration
#------------------------------------------------------------------------------

## This is an application.

```

---


### リモートホストで Jupyter Notebook サーバーを起動する {#run-jupyter-notebook-server-on-remote-host}
リモートホスト側で Jupyter Notebook サーバーを起動します。
```
jupyter notebook
```

---


### 手元のコンピューターから SSH トンネルでリモートサーバーに接続する {#use-ssh-tunnel-to-connect-to-the-remote-server-from-your-local-machine}
手元のコンピューターで SSH トンネルを使い、Jupyter Notebook サーバーに接続します。

```
ssh -N -f -L localhost:8889:localhost:8889 username@your_remote_host_name
```

---


### ブラウザーで Jupyter Notebook を使う {#use-jupyter-notebook-in-your-browser}
Jupyter Notebook サーバーが生成したリンクを手元のブラウザーで開くと、ノートブックが使えるようになります。
`http://127.0.0.1:8889/?token=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

## 訂正履歴 {#correction}

- **2026-12-21 · A64** インストーラーの違い、リポジトリの利用規約、カーネルのインストールについて説明を分けました。
