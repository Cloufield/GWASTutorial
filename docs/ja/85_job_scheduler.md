# ジョブ管理システム {#job-scheduling-system}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../85_job_scheduler/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


高性能計算（HPC）クラスターで計算を実行するときには、ジョブ管理システム（ワークロードマネージャー、バッチシステムとも呼ばれます）が欠かせません。ジョブを待ち行列（キュー）に登録し、利用者間で計算資源を公平に割り当てます。

!!! note "ジョブスケジューラーを使う場面"
    例えば、以下の場合にジョブスケジューラーを使います。

    - 数分を超える時間のかかる解析を実行するとき
    - 共有の計算クラスターで作業するとき
    - CPU コア、メモリ、GPU などの資源を指定するとき
    - 複数のジョブを並列に実行するとき

---


## 代表的なジョブ管理システム {#common-job-scheduling-systems}

よく利用されているシステムを 2 つ紹介します。

- **[Slurm Workload Manager](https://slurm.schedmd.com/documentation.html)**　大学や研究機関の計算環境で広く使われています。
- **[Univa Grid Engine（UGE）](https://en.wikipedia.org/wiki/Univa_Grid_Engine)**　Sun Grid Engine（SGE）の流れをくむシステムで、さまざまな HPC 環境で使われています。

---


## Slurm Workload Manager {#slurm-workload-manager}

---


### 基本コマンド {#basic-commands}

- `sbatch <script.sh>`　ジョブスクリプトをキューに投入します。
- `squeue` または `sq`　キューの状態を確認します。
- `scancel <job_id>`　実行中または待機中のジョブを取り消します。
- `sinfo`　ノードとパーティションの情報を表示します。
- `sacct`　ジョブの資源利用実績を確認します。

!!! example "ジョブの状態を確認する"
    ```bash
    # View all jobs in queue
    $ squeue
    
    # View your jobs only
    $ squeue -u $USER
    
    # View detailed information
    $ squeue -l
    ```

---


### Slurm のジョブスクリプト例 {#slurm-job-script-example}

ジョブスクリプト（例　`my_job.sh`）を作成します。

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

ジョブの終了ステータスと、作業ディレクトリ内の `results.log` および `results.frq` を確認してください。同時に実行するジョブには別々の出力ファイル名の接頭辞を指定します。
ジョブを投入します。

```bash
$ sbatch my_job.sh
```

---


### Slurm でよく使う指示行 {#common-slurm-directives}

- `#SBATCH --job-name=<name>`　ジョブ名
- `#SBATCH --output=<file>`　標準出力ファイル
- `#SBATCH --error=<file>`　標準エラー出力ファイル
- `#SBATCH --time=<time>`　実行時間の上限（経過時間を HH:MM:SS 形式で指定）
- `#SBATCH --nodes=<n>`　ノード数
- `#SBATCH --ntasks=<n>`　タスク数
- `#SBATCH --cpus-per-task=<n>`　タスクあたりの CPU 数
- `#SBATCH --mem=<size>`　必要なメモリ量（例　8G、16G）
- `#SBATCH --partition=<name>`　パーティションまたはキュー

---


## Univa Grid Engine (UGE) {#univa-grid-engine-uge}

---


### 基本コマンド {#basic-commands_1}

- `qsub <script.sh>`　ジョブスクリプトをキューに投入します。
- `qstat`　キューの状態を確認します。
- `qdel <job_id>`　実行中または待機中のジョブを取り消します。
- `qhost`　実行ホストの情報を表示します。

!!! example "ジョブの状態を確認する"
    ```bash
    # View all jobs in queue
    $ qstat
    
    # View your jobs only
    $ qstat -u $USER
    
    # View detailed information
    $ qstat -f <job_id>
    ```

---


### UGE のジョブスクリプト例 {#uge-job-script-example}

ジョブスクリプト（例　`my_job.sh`）を作成します。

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

ジョブを投入します。

```bash
$ qsub my_job.sh
```

---


### UGE でよく使う指示行 {#common-uge-directives}

- `#$ -S /bin/bash`　使用するシェル
- `#$ -cwd`　現在の作業ディレクトリでジョブを実行
- `#$ -o <file>`　標準出力ファイル
- `#$ -e <file>`　標準エラー出力ファイル
- `#$ -q <queue>`　キュー名
- `#$ -l <resource>`　必要な資源（例　`mem_req=8G,s_vmem=8G`）
- `#$ -pe <parallel_env> <slots>`　並列環境とスロット数（コア数）

!!! example "本チュートリアルで使う UGE スクリプト"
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


## ジョブ管理のポイント {#best-practices}

!!! tip "ジョブを投入するときのヒント"
    - **必要な資源を適切に見積もる**　メモリや時間は不足しない範囲で、必要な分だけ要求します。
    - **わかりやすい名前を付ける**　自分のジョブを見分けやすくなります。
    - **出力先を指定する**　ホームディレクトリが散らからないように標準出力とエラー出力のファイルを指定します。
    - **小規模なジョブから試す**　大規模なジョブを投入する前にスクリプトの動作を確認します。
    - **キューの利用規則を確認する**　キューによって時間や資源の上限が異なる場合があります。
    - **ジョブを監視する**　エラーに早く気づけるように、定期的に状態を確認します。

!!! warning "計算資源の上限"
    - 要求したメモリ量や時間を超えるとジョブが強制終了されます。
    - 要求する資源が多すぎると、ジョブの開始が遅れることがあります。
    - 既定の上限はクラスターの利用案内で確認してください。

---


## 参考資料 {#additional-resources}

- **Slurm**　[公式ドキュメント](https://slurm.schedmd.com/documentation.html)
- **UGE**　[Wikipedia の Univa Grid Engine の項目](https://en.wikipedia.org/wiki/Univa_Grid_Engine)
- システム固有の資料や利用できるキューについては、クラスターの管理者に確認してください。

## 訂正履歴 {#correction}

- **2026-12-21 · A70** 両方のスケジューラーの例にアレル頻度の推定を追加しました。
- **2026-12-21** リストが正しく表示されるよう Markdown の空行を調整しました。
