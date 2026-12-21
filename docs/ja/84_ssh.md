# SSH {#ssh}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../84_ssh/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


**SSH** は **Secure Shell Protocol** の略です。リモートサーバーに安全に接続できます。

テレビのリモコンを使うと離れた場所からテレビを操作できますね。同じように、SSH を使えばインターネットを通じて手元のコンピューターから遠くのコンピューターを操作できます。通信を暗号化したまま、目の前にあるコンピューターと同じ感覚でコマンドを実行したり、ファイルを転送したりできます。

![SSH 接続の概要](https://user-images.githubusercontent.com/40289485/210223930-1138fb9f-5230-415d-a595-3239113372c8.png)

---


## リモートサーバーへのログイン {#login-to-remote-server}

```Bash
ssh <username>@<host>
```

管理者にアカウントの発行とネットワークへのアクセスを依頼し、ホスト名と認証要件を確認します。新しい鍵が必要になるのは、鍵認証が必須で、承認済みの鍵がない場合だけです。パスワードや証明書、多要素認証（MFA）を併用したシングルサインオン（SSO）を使う環境もあります。ホスト鍵を受け入れる前に、信頼できる経路でフィンガープリントを照合してください。

---


## SSH 鍵 {#ssh-keys}

---


### RSA に対応するサーバー用の鍵の生成（必要な場合） {#optional-key-generation-for-servers-that-accept-rsa}

秘密鍵はパスフレーズで保護します。同名のファイルがすでにある場合は別の名前を選びます。共有するのは公開鍵だけです。

```Bash
ssh-keygen -t rsa -b 4096
```

公開鍵と秘密鍵のペアが作成されます。

- **公開鍵**　`~/.ssh/id_rsa.pub`
- **秘密鍵**　`~/.ssh/id_rsa`

!!! warning
    秘密鍵を他の人と共有しないでください。  

---


### リモートサーバーへの公開鍵のコピー {#copy-public-key-to-remote-server}

手元の公開鍵を接続先のサーバーの `~/.ssh/authorized_keys` に追加します。

手動で追加することも、`ssh-copy-id` コマンドを使うこともできます。

```Bash
ssh-copy-id <username>@<host>
```

このコマンドは公開鍵をリモートサーバーの `~/.ssh/authorized_keys` に自動的にコピーします。

---


## ファイル転送 {#file-transfer}

以下では、手元のコンピューターで作業します。

---


### リモートホストから手元にファイルをダウンロードする {#download-files-from-remote-host-to-local-machine}

```Bash
scp <username>@<host>:remote_path local_path
```

---


### 手元からリモートホストにファイルをアップロードする {#upload-files-from-local-machine-to-remote-host}

```Bash
scp local_path <username>@<host>:remote_path
```

!!! info "ディレクトリのコピー"

    `-r` は再帰的にコピーするオプションです。ディレクトリ全体を転送するときに使います。

!!! example
    手元の作業ディレクトリをリモートホストのホームディレクトリにコピーします。
    ```Bash
    scp -r /home/gwaslab/work gwaslab@remote.com:/home/gwaslab 
    ```

---


## SSH トンネリング {#ssh-tunneling}

---


### ローカルポートフォワーディング {#local-port-forwarding}

!!! quote
    SSH クライアントは指定されたポートで接続を待ち受けます。そのポートへの接続を SSH トンネル経由でリモートの SSH サーバーに転送し、サーバーが宛先のコンピューターの指定ポートに接続します。宛先には、SSH サーバー自身も別のコンピューターも指定できます。[Linuxize の解説](https://linuxize.com/post/how-to-setup-ssh-tunneling/)

`-L` はローカルポートフォワーディングを指定します。

```Bash
ssh -L [local_IP:]local_PORT:destination:destination_PORT <username>@<host>
```

!!! example
    手元のポート 8080 をリモートサーバーのポート 80 に転送します。
    ```Bash
    ssh -L 8080:localhost:80 <username>@<host>
    ```
    手元のコンピューターで `localhost:8080` を開くと、リモートサーバーのポート 80 にアクセスできます。

---


### リモートポートフォワーディング {#remote-port-forwarding}

`-R` はリモートポートフォワーディング（リバーストンネリング）を指定します。

```Bash
ssh -R [remote_IP:]remote_PORT:destination:destination_PORT <username>@<host>
```

これにより、リモートサーバーから手元のコンピューターのサービスにアクセスできます。

---


## SSH のその他のオプション {#other-ssh-options}

- `-f`　バックグラウンドで実行します。
- `-p`　接続に使うポートを指定します（既定値は 22）。
- `-N`　リモートホストでコマンドを実行しません。ポート転送だけを行う場合に便利です。
- `-v`　詳細情報を表示します。`-vv` や `-vvv` でさらに詳しく表示できます。
- `-X`　X11 転送を有効にします（GUI アプリケーション用）。
- `-C`　圧縮を有効にします。
- `-i`　認証に使う鍵ファイル（秘密鍵）を指定します。

!!! example
    標準以外のポートを使い、詳細情報を表示しながらサーバーに接続する例です。
    ```Bash
    ssh -p 2222 -v <username>@<host>
    ```

## 訂正履歴 {#correction}

- **2026-12-21 · A69** 鍵の生成が必要な条件と接続先の確認方法を明記しました。
