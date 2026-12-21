# 适用于 Linux 的 Windows 子系统 {#windows-linux-subsystem}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../82_windows_linux_subsystem/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


本节简要演示如何在 Windows 上安装适用于 Linux 的 Windows 子系统（Windows Subsystem for Linux，WSL）。

---


## 官方文档 {#official-documents}

- 英文版 [https://docs.microsoft.com/en-us/windows/wsl/install](https://docs.microsoft.com/en-us/windows/wsl/install)
- 日文版 [https://docs.microsoft.com/ja-jp/windows/wsl/install](https://docs.microsoft.com/ja-jp/windows/wsl/install)
- 中文版 [https://docs.microsoft.com/zh-cn/windows/wsl/install](https://docs.microsoft.com/zh-cn/windows/wsl/install)

---


## 系统要求 {#prerequisites}

需要运行 Windows 10 版本 2004 或更高版本（内部版本号 19041 或更高），或 Windows 11。

---


## 安装步骤 {#installation-steps}

---


### 第一步　以管理员身份打开终端 {#step-1-open-terminal-as-administrator}

右键单击终端图标，选择“以管理员身份运行”。

---


### 第二步　安装 WSL {#step-2-install-wsl}

运行以下命令。

```bash
wsl.exe --install
```

<img width="738" alt="install_wsl" src="https://user-images.githubusercontent.com/40289485/187106933-9578a013-0d22-40a6-95af-20d97838400e.PNG">

---


### 第三步　重启计算机 {#step-3-reboot-your-computer}

重启计算机以完成安装。

---


### 第四步　运行子系统 {#step-4-run-the-subsystem}

重启后，从“开始”菜单启动子系统，也可以在命令提示符中输入 `wsl`。

<img width="738" alt="username" src="https://user-images.githubusercontent.com/40289485/187106625-714e1b8d-fc29-4995-b414-48040dffdfb7.PNG">

---


### 第五步　设置用户名和密码 {#step-5-setup-username-and-password}

按提示为你的 Linux 发行版创建用户名和密码。

<img width="738" alt="username_password" src="https://user-images.githubusercontent.com/40289485/187106674-2129caf0-ec72-4632-93a1-7f2e63519174.PNG">

---


### 第六步　开始使用 {#step-6-ready-to-go}

WSL 安装完成！现在可以在 Windows 环境中使用 Linux 命令了。

<img width="738" alt="successful_installation" src="https://user-images.githubusercontent.com/40289485/187106730-1f1de14d-9d47-496d-8a57-73303413d83f.PNG">

---


## 补充说明 {#additional-notes}

- `wsl.exe --install` 默认安装 WSL2。这是当前推荐大多数用户使用的最新版本。
- 在 WSL 中可通过挂载路径访问 Windows 文件，例如 C 盘对应 `/mnt/c/`。
- 运行 `wsl --update` 更新 WSL。
- 运行 `wsl --version` 查看 WSL 版本。
