# SSH {#ssh}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../84_ssh/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


**SSH** 是**安全外壳协议（Secure Shell Protocol）**的缩写，可用于安全地连接远程服务器。

SSH 可以让你通过互联网安全地访问和控制另一台计算机。就像坐在房间的另一头用遥控器操作电视一样，你可以从本机操作远程计算机，执行命令、传输文件，就和坐在那台计算机前工作一样。整个过程中，连接始终受到加密保护。

![SSH 连接示意图](https://user-images.githubusercontent.com/40289485/210223930-1138fb9f-5230-415d-a595-3239113372c8.png)

---


## 登录远程服务器 {#login-to-remote-server}

```Bash
ssh <username>@<host>
```

请向管理员申请账号和网络访问权限，获取主机名并确认身份验证要求。只有服务器要求密钥认证且你还没有获准使用的密钥时，才需要生成新密钥。其他配置可能使用密码、证书或结合多因素认证（MFA）的单点登录（SSO）。接受主机指纹前，请通过可信渠道核实。

---


## SSH 密钥 {#ssh-keys}

---


### 为接受 RSA 的服务器生成密钥（可选） {#optional-key-generation-for-servers-that-accept-rsa}

使用口令保护私钥。如果已存在同名文件，请选用新文件名。只向他人提供公钥。

```Bash
ssh-keygen -t rsa -b 4096
```

运行后会生成一对密钥，默认路径如下。

- **公钥**　`~/.ssh/id_rsa.pub`
- **私钥**　`~/.ssh/id_rsa`

!!! warning
    不要将私钥交给其他人。    

---


### 将公钥复制到远程服务器 {#copy-public-key-to-remote-server}

需要将本机的公钥添加到远程服务器上的 `~/.ssh/authorized_keys` 文件中。

可以手动添加，也可以使用 `ssh-copy-id` 命令。

```Bash
ssh-copy-id <username>@<host>
```

这条命令会自动将公钥复制到远程服务器的 `~/.ssh/authorized_keys` 文件中。

---


## 文件传输 {#file-transfer}

假设你正在本机上操作。

---


### 从远程主机下载文件到本机 {#download-files-from-remote-host-to-local-machine}

```Bash
scp <username>@<host>:remote_path local_path
```

---


### 从本机上传文件到远程主机 {#upload-files-from-local-machine-to-remote-host}

```Bash
scp local_path <username>@<host>:remote_path
```

!!! info "复制目录"

    `-r` 表示递归复制。传输整个目录时需要使用此选项。

!!! example
    将本机的工作目录复制到远程主机的用户主目录。
    ```Bash
    scp -r /home/gwaslab/work gwaslab@remote.com:/home/gwaslab 
    ```

---


## SSH 隧道 {#ssh-tunneling}

---


### 本地端口转发 {#local-port-forwarding}

!!! quote
    在这种转发方式下，SSH 客户端监听指定端口，将连接到该端口的请求通过隧道转发至远程 SSH 服务器的指定端口，再由服务器连接目标计算机上的相应端口。目标计算机可以是远程 SSH 服务器本身，也可以是其他计算机。[https://linuxize.com/post/how-to-setup-ssh-tunneling/](https://linuxize.com/post/how-to-setup-ssh-tunneling/)

`-L` 表示本地端口转发。

```Bash
ssh -L [local_IP:]local_PORT:destination:destination_PORT <username>@<host>
```

!!! example
    将本地端口 8080 转发到远程服务器的端口 80。
    ```Bash
    ssh -L 8080:localhost:80 <username>@<host>
    ```
    随后，若要访问远程服务器的端口 80，只需在本机打开 `localhost:8080`。

---


### 远程端口转发 {#remote-port-forwarding}

`-R` 表示远程端口转发（反向隧道）。

```Bash
ssh -R [remote_IP:]remote_PORT:destination:destination_PORT <username>@<host>
```

这样远程服务器就可以访问本机上的服务。

---


## SSH 的其他选项 {#other-ssh-options}

- `-f`　放入后台运行
- `-p`　指定连接端口（默认 22）
- `-N`　不在远程主机上执行命令（适合只需端口转发的情况）
- `-v`　输出详细信息（用 `-vv` 或 `-vvv` 获取更多细节）
- `-X`　启用 X11 转发（用于图形界面应用）
- `-C`　启用压缩
- `-i`　指定身份文件（私钥）

!!! example
    通过非标准端口连接服务器并显示详细信息。
    ```Bash
    ssh -p 2222 -v <username>@<host>
    ```

## 更正记录 {#correction}

- **2026-12-21 · A69** 明确生成密钥的适用条件及主机身份验证要求。
