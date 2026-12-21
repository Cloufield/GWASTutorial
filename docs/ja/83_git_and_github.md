# Git と GitHub {#git-and-github}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../83_git_and_github/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


## Git {#git}
Git は高機能なバージョン管理ソフトウェアです。プロジェクト内のファイルの変更履歴を追跡でき、複数人で共同作業を進められます。  

詳細は [Git 公式サイト](https://git-scm.com/)を参照してください。

---


## GitHub {#github}
GitHub はクラウド上で Git リポジトリを提供するオンラインプラットフォームです。

[https://github.com/](https://github.com/)

---


### アカウントの作成 {#create-a-new-id}

GitHub のユーザー登録ページを開きます。

[https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home)

---


### リポジトリのクローン {#clone-a-repository}


<img width="800" alt="Screenshot 2022-12-26 at 15 55 22" src="https://user-images.githubusercontent.com/40289485/209514889-cc5f4890-d1d7-400a-b28e-99da04a52f22.png">

書式
`git clone <the url you just copied>`

実行例
`git clone https://github.com/Cloufield/GWASTutorial.git`

---


### 作業中のリポジトリの更新 {#update-the-current-repository}
`git pull`

---


### Git の初期設定 {#git-setup}
```
$ git config --global user.name "myusername"
$ git config --global user.email myusername@myemail.com
```

---


### アクセストークンの作成 {#create-access-tokens}

個人用アクセストークンの作成方法は GitHub の公式ドキュメントを参照してください。

[https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

!!! info "参考資料"

    - GitHub のトレーニング教材 [https://training.github.com/](https://training.github.com/)
    - Git のブランチ操作の練習 [https://learngitbranching.js.org/](https://learngitbranching.js.org/)
