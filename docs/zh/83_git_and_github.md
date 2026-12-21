# Git 和 GitHub {#git-and-github}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../83_git_and_github/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## Git {#git}
Git 是一款功能强大的版本控制软件，可以跟踪项目中所有文件的变更，支持多位贡献者协作。  

详情请参阅 [https://git-scm.com/](https://git-scm.com/)。

---


## GitHub {#github}
GitHub 是提供云端 Git 仓库的在线平台。

[https://github.com/](https://github.com/)

---


### 注册新账号 {#create-a-new-id}

GitHub 注册页面

[https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home)

---


### 克隆仓库 {#clone-a-repository}


<img width="800" alt="Screenshot 2022-12-26 at 15 55 22" src="https://user-images.githubusercontent.com/40289485/209514889-cc5f4890-d1d7-400a-b28e-99da04a52f22.png">

语法
`git clone <the url you just copied>`

示例
`git clone https://github.com/Cloufield/GWASTutorial.git`

---


### 更新当前仓库 {#update-the-current-repository}
`git pull`

---


### 配置 Git {#git-setup}
```
$ git config --global user.name "myusername"
$ git config --global user.email myusername@myemail.com
```

---


### 创建访问令牌 {#create-access-tokens}

有关如何创建个人访问令牌，请参阅以下 GitHub 官方文档。

[https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

!!! info "实用资源"

    - GitHub 培训 [https://training.github.com/](https://training.github.com/)
    - 学习 Git 分支 [https://learngitbranching.js.org/](https://learngitbranching.js.org/)
