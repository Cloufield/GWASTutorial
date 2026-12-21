# 作业调度系统 {#job-scheduling-system}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../85_job_scheduler/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


作业调度系统也称为工作负载管理器或批处理系统，是在高性能计算（High-Performance Computing，HPC）集群上运行计算任务的必备工具。它负责分配资源、安排作业排队，并确保各用户公平使用计算资源。

!!! note "何时使用作业调度器"
    以下场景通常会用到作业调度器。

    - 运行耗时超过几分钟的长时间分析
    - 在共享计算集群上工作
    - 需要指定计算资源（CPU 核心数、内存、GPU）
    - 并行运行多个作业

---


## 常见的作业调度系统 {#common-job-scheduling-systems}

下面介绍两种最常用的作业调度系统。

- **[Slurm 工作负载管理器](https://slurm.schedmd.com/documentation.html)**　广泛用于高校和科研计算环境。
- **[Univa Grid Engine（UGE）](https://en.wikipedia.org/wiki/Univa_Grid_Engine)**　也称为 Sun Grid Engine（SGE），常用于多种 HPC 环境。

---


## Slurm 工作负载管理器 {#slurm-workload-manager}

---


### 基本命令 {#basic-commands}

- `sbatch <script.sh>`　将作业脚本提交到队列
- `squeue` 或 `sq`　查看作业队列状态
- `scancel <job_id>`　取消运行中或排队中的作业
- `sinfo`　显示节点和分区信息
- `sacct`　查看作业的资源使用记录

!!! example "查看作业状态"
    ```bash
    # View all jobs in queue
    $ squeue
    
    # View your jobs only
    $ squeue -u $USER
    
    # View detailed information
    $ squeue -l
    ```

---


### Slurm 作业脚本示例 {#slurm-job-script-example}

创建作业脚本，例如 `my_job.sh`。

```bash
#!/bin/bash
#SBATCH --job-name=my_analysis
#SBATCH --output=output_%j.log
#SBATCH --error=error_%j.log
#SBATCH --time=01:00:00
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G

# Load required modules (if using module system)
# module load plink/1.9

# Your analysis commands
plink --bfile data --freq --out results || exit 1
test -s results.log && test -s results.frq || exit 1
```

检查作业退出状态，并查看作业工作目录下的 `results.log` 和 `results.frq`。并发运行多个作业时，应分别指定不同的输出文件名前缀。
提交作业。

```bash
$ sbatch my_job.sh
```

---


### 常用 Slurm 指令 {#common-slurm-directives}

- `#SBATCH --job-name=<name>`　设置作业名称
- `#SBATCH --output=<file>`　指定标准输出文件
- `#SBATCH --error=<file>`　指定标准错误文件
- `#SBATCH --time=<time>`　设置最长实际运行时间（格式为 HH:MM:SS）
- `#SBATCH --nodes=<n>`　指定节点数
- `#SBATCH --ntasks=<n>`　指定任务数
- `#SBATCH --cpus-per-task=<n>`　指定每个任务使用的 CPU 数
- `#SBATCH --mem=<size>`　指定所需内存（如 8G、16G）
- `#SBATCH --partition=<name>`　指定分区或队列

---


## Univa Grid Engine (UGE) {#univa-grid-engine-uge}

---


### 基本命令 {#basic-commands_1}

- `qsub <script.sh>`　将作业脚本提交到队列
- `qstat`　查看作业队列状态
- `qdel <job_id>`　取消运行中或排队中的作业
- `qhost`　显示执行主机的信息

!!! example "查看作业状态"
    ```bash
    # View all jobs in queue
    $ qstat
    
    # View your jobs only
    $ qstat -u $USER
    
    # View detailed information
    $ qstat -f <job_id>
    ```

---


### UGE 作业脚本示例 {#uge-job-script-example}

创建作业脚本，例如 `my_job.sh`。

```bash
#!/bin/bash
#$ -S /bin/bash
#$ -cwd
#$ -o output.log
#$ -e error.log
#$ -q default.q
#$ -l mem_req=8G,s_vmem=8G
#$ -pe def_slot 4

# Set environment variables
export PATH=~/tools/bin:$PATH
export OMP_NUM_THREADS=4

# Your analysis commands
plink --bfile data --freq --out results || exit 1
test -s results.log && test -s results.frq || exit 1
```

提交作业。

```bash
$ qsub my_job.sh
```

---


### 常用 UGE 指令 {#common-uge-directives}

- `#$ -S /bin/bash`　指定 shell
- `#$ -cwd`　在当前工作目录中运行作业
- `#$ -o <file>`　指定标准输出文件
- `#$ -e <file>`　指定标准错误文件
- `#$ -q <queue>`　指定队列名称
- `#$ -l <resource>`　指定资源需求（如 `mem_req=8G,s_vmem=8G`）
- `#$ -pe <parallel_env> <slots>`　指定并行环境和槽位数（核心数）

!!! example "教程中的 UGE 脚本"
    ```bash
    #!/bin/bash
    #$ -S /bin/bash
    #$ -cwd
    #$ -o temp
    #$ -e temp
    #$ -q '!mjobs_rerun.q' 
    #$ -l mem_req=18G,s_vmem=18G 
    #$ -pe def_slot 1
    export PATH=~/tools/bin:$PATH
    export OMP_NUM_THREADS=1
    
    # Your commands here
    ```

---


## 良好实践 {#best-practices}

!!! tip "提交作业的建议"
    - **准确估算资源**　申请足够的内存和运行时间，避免过量申请。
    - **为作业取有意义的名称**　方便辨认自己的作业。
    - **重定向输出**　始终指定输出文件和错误文件，避免文件堆积在主目录中。
    - **先测试小作业**　确认脚本可以正常运行，再提交大作业。
    - **查看队列策略**　不同队列的时间限制和资源限制可能不同。
    - **持续监控作业**　定期检查作业状态，尽早发现错误。

!!! warning "资源限制"
    - 作业使用的内存或时间超出申请额度时，系统会终止作业。
    - 申请过多资源可能延长排队时间。
    - 请查阅所在集群的文档，了解默认限制。

---


## 其他资源 {#additional-resources}

- **Slurm**　[官方文档](https://slurm.schedmd.com/documentation.html)
- **UGE**　[维基百科的 Univa Grid Engine 条目](https://en.wikipedia.org/wiki/Univa_Grid_Engine)
- 请向集群管理员了解本系统的使用文档和可用队列。

## 更正记录 {#correction}

- **2026-12-21 · A70** 在两种调度器的作业示例中加入频率估计。
- **2026-12-21** 补充空行，确保 Markdown 正确渲染列表。
