# Jupyter 笔记本 {#jupyter-notebook}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../81_jupyter_notebook/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


Notebook 和 ipykernel 可能需要分别安装。先激活目标环境，检查其软件包渠道，再安装并验证这两个软件包。

```bash
conda install notebook jupyterlab ipykernel
jupyter lab --version
python -m jupyter --version
```


# 在本机或远程服务器上使用 Jupyter 笔记本 {#using-jupyter-notebook-on-a-local-or-remote-server}
<img width="1417" alt="image" src="https://user-images.githubusercontent.com/40289485/161498444-da572340-5ffb-42be-b7c9-02f06c12097b.png">

---



## 使用默认配置 {#using-the-default-configuration}

---


### 本机 {#local-machine}

可以从 Anaconda 界面或其他集成开发环境（IDE）中打开 Jupyter。

如果使用终端，输入以下命令即可。
```
jupyter-lab --port 9000 &          
```

然后在浏览器中打开生成的链接。
```
http://localhost:9000/lab?token=???
http://127.0.0.1:9000/lab?token=???
```

---



### 远程服务器 {#remote-server}

在远程服务器的命令行中启动 Jupyter 并指定端口。
```
jupyter-lab --ip 0.0.0.0 --port 9000 --no-browser &
```
这会生成与上文格式相同的地址。

接下来，在本机使用 SSH 监听该端口。
```
ssh -NfL localhost:9000:localhost:9000 user@host
```
注意，`localhost:9000:localhost:9000` 按 `localmachine:localport:remotemachine:remotehost` 的顺序填写，四部分依次对应本机地址、本地端口、远端目标地址和目标端口。`user@host` 表示远程服务器的用户名和地址。

完成后，在浏览器中打开上面的链接。

---





## 使用自定义配置 {#using-customized-configuration}

操作步骤

- [创建配置文件](#create-the-configuration-file)
- [添加端口信息](#add-the-port-information)
- [在远程主机上启动 Jupyter Notebook 服务](#run-jupyter-notebook-server-on-remote-host)
- [从本机通过 SSH 隧道连接远程服务器](#use-ssh-tunnel-to-connect-to-the-remote-server-from-your-local-machine)
- [在浏览器中使用 Jupyter 笔记本](#use-jupyter-notebook-in-your-browser)

---


### 创建配置文件 {#create-the-configuration-file}

如果尚无 Jupyter Notebook 配置文件，请运行以下命令创建。
```
jupyter notebook --generate-config
```

文件通常保存在以下位置。
```
~/.jupyter/jupyter_notebook_config.py
```

配置文件开头几行如下所示。

```
head ~/.jupyter/jupyter_notebook_config.py
# Configuration file for jupyter-notebook.

#------------------------------------------------------------------------------
# Application(SingletonConfigurable) configuration
#------------------------------------------------------------------------------

## This is an application.
```

---


### 添加端口信息 {#add-the-port-information}

将 `c.NotebookApp.port =8889` 添加到配置文件中并保存。
端口号可按需修改。
```
# Configuration file for jupyter-notebook.

c.NotebookApp.port = 8889

#------------------------------------------------------------------------------
# Application(SingletonConfigurable) configuration
#------------------------------------------------------------------------------

## This is an application.

```

---


### 在远程主机上启动 Jupyter Notebook 服务 {#run-jupyter-notebook-server-on-remote-host}
在远程主机上运行以下命令启动服务。
```
jupyter notebook
```

---


### 从本机通过 SSH 隧道连接远程服务器 {#use-ssh-tunnel-to-connect-to-the-remote-server-from-your-local-machine}
在本机上，通过 SSH 隧道连接 Jupyter Notebook 服务。

```
ssh -N -f -L localhost:8889:localhost:8889 username@your_remote_host_name
```

---


### 在浏览器中使用 Jupyter 笔记本 {#use-jupyter-notebook-in-your-browser}
在本机浏览器中打开 Jupyter Notebook 服务生成的链接，即可访问笔记本。
`http://127.0.0.1:8889/?token=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

## 更正记录 {#correction}

- **2026-12-21 · A64** 区分安装程序、仓库使用条款和内核安装步骤。
