# Windows Subsystem for Linux（WSL） {#windows-linux-subsystem}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../82_windows_linux_subsystem/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


この節では、Windows Subsystem for Linux（WSL）を使って Windows 上に Linux 環境を導入する手順を紹介します。

---


## 公式ドキュメント {#official-documents}

- [英語版](https://docs.microsoft.com/en-us/windows/wsl/install)
- [日本語版](https://docs.microsoft.com/ja-jp/windows/wsl/install)
- [中国語版](https://docs.microsoft.com/zh-cn/windows/wsl/install)

---


## 前提条件 {#prerequisites}

Windows 10 バージョン 2004 以降（ビルド 19041 以降）または Windows 11 が必要です。

---


## インストール手順 {#installation-steps}

---


### 手順 1　管理者としてターミナルを開く {#step-1-open-terminal-as-administrator}

ターミナルのアイコンを右クリックし、管理者として実行するオプションを選びます。

---


### 手順 2　WSL をインストールする {#step-2-install-wsl}

次のコマンドを実行します。

```bash
wsl.exe --install
```

<img width="738" alt="install_wsl" src="https://user-images.githubusercontent.com/40289485/187106933-9578a013-0d22-40a6-95af-20d97838400e.PNG">

---


### 手順 3　コンピューターを再起動する {#step-3-reboot-your-computer}

コンピューターを再起動してインストールを完了します。

---


### 手順 4　Linux 環境を起動する {#step-4-run-the-subsystem}

再起動後、スタートメニューから起動するか、コマンドプロンプトに `wsl` と入力します。

<img width="738" alt="username" src="https://user-images.githubusercontent.com/40289485/187106625-714e1b8d-fc29-4995-b414-48040dffdfb7.PNG">

---


### 手順 5　ユーザー名とパスワードを設定する {#step-5-setup-username-and-password}

画面の指示に従い、インストールした Linux ディストリビューションで使うユーザー名とパスワードを設定します。

<img width="738" alt="username_password" src="https://user-images.githubusercontent.com/40289485/187106674-2129caf0-ec72-4632-93a1-7f2e63519174.PNG">

---


### 手順 6　準備完了 {#step-6-ready-to-go}

これで WSL のインストールは完了です。Windows 環境で Linux コマンドが使えます。

<img width="738" alt="successful_installation" src="https://user-images.githubusercontent.com/40289485/187106730-1f1de14d-9d47-496d-8a57-73303413d83f.PNG">

---


## 補足 {#additional-notes}

- `wsl.exe --install` では、既定で多くのユーザーに推奨される新しいバージョンの WSL2 がインストールされます。
- WSL から Windows の C ドライブにあるファイルにアクセスするには `/mnt/c/` を使います。
- WSL の更新には `wsl --update` を実行します。
- WSL のバージョンを確認するには `wsl --version` を実行します。
