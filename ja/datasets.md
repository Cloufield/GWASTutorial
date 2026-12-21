# データセットと参照パネル

初めて GWAS を行う方は、[サンプルデータ](01_Dataset.md#download)から始めてください。GWAS 後の解析では、下の表から研究を選び、各章の手順に沿ってデータを準備します。

**このページの目次**

[TOC]

## GWAS 要約統計量

{studies}

{cases}。

N は各研究の総サンプル数です。日本のバイオバンク・ジャパン（BBJ）の結果は [{bbj[release]}]({bbj[paper]})、韓国の BMI 研究は [{koges[release]}]({koges[paper]}) に基づきます。[KoGES ブラウザ]({koges[assembly_source]})の座標系は {koges[build]} です。

リポジトリのルートで Python 3.10 以上を使い、**BBJ の 4 研究すべて**と HapMap3 の対応表をキャッシュします。4 研究のファイルは圧縮状態で合計 {size:.2f} GB です。

```bash
python3 scripts/prepare_data.py catalog
```

オフラインで使う場合は、新しい作業コピーに `.gwas-data/` をコピーするか、`GWAS_CATALOG_DIR` に絶対パスを設定します。上のコマンドの末尾に `--offline` を付けるとキャッシュを検証できます。[メンデルランダム化（MR）](16_mendelian_randomization.md#gwas-summary-statistics)では、別途 KoGES のダウンロードも必要です。

{downloads}

??? note "変異 ID と効果アレル"
    BBJ の 4 ファイルにはいずれも `variant_id` の欠損があります。準備スクリプトは GRCh37 の染色体、位置、順序を問わないアレルの組で変異を照合します。A/T と C/G の組や P 値が 0 の行を除き、一意に対応し統計量が有効な常染色体上の一塩基変異（SNV）だけを残します。

    LDSC では `A1`、T2D のファイルでは `Allele2` が効果アレルです。第 10、16、45 章では元の研究データは共通ですが、マーカーを選ぶパネルが異なります。派生ファイルは章ごとに分けて保存してください。

**その他の GWAS の例**

{other}

## 個人単位のデータ

{sample}

同梱されている PLINK ファイルは元の場所で展開します。シミュレーションで作成した形質はそれぞれ別の実習に使います。

```bash
bash 01_Dataset/download_sampledata.sh --offline
```

{bundled}

## LD 参照パネル

{ld}

HapMap3 の対応表は rsID の付与に使います。LDSC の `--merge-alleles` には別のアレル一覧を使います。ディレクトリ構成とコマンドは [LDSC の準備](08_LDSC.md#download-reference-files)をご覧ください。

{public}

!!! warning "料金をリクエスト元が負担するリソース"
    公開データのダウンロードスクリプトは Broad の EAS と Cahoy の LD スコアをスキップします。手元のコピーを使うか、課金条件を確認したうえでクラウドからのダウンロード手順に従ってください。

## アノテーション用リソース

{annotation}

{gene}

## 分子 QTL データ

{qtl}

{mqtl[checked]} に [EAS mQTL のアーカイブ]({mqtl[url]})へのアクセスで {mqtl[status]} が返されました。SMR には `{mqtl[file]}` を手元に用意するか、対応する `.besd`、`.esi`、`.epi` の組を `45_functional_interpretation/EAS_mQTL/` に配置してください。

## 参照ゲノム

{genome}

データの結合前にゲノムビルドと染色体名を確認してください。リリースと座標変換の内容も記録します。

## 出典と検証

データを共有する前に、[第三者の権利に関する注意事項](THIRD_PARTY_NOTICES.md)で出典の表示方法と再利用条件をご確認ください。

**検証済み**はダウンロードしたファイルのチェックサムが一致したことを示します。**一覧のみ**は提供元がチェックサムを公開しており、ファイル全体の確認がまだ必要です。**ヘッダーのみ**は列名だけを確認したことを示します。確認日のないリンクは手作業で準備する際の参考資料です。第 41 章と第 45 章のリンクはリポジトリ内の該当箇所を開きます。

このページと準備スクリプトは共通の[データセット一覧](https://github.com/Cloufield/GWASTutorial/blob/main/datasets.yml)を参照します。変更後は `python3 scripts/render_datasets.py` で英語版を更新し、多言語版のエクスポートを実行してください。

## 修正履歴

- **2026-12-21** 教材用データセット、参照パネルの要件、検証記録をまとめました。
- **2026-12-21** 権利に関する注意事項、METAL の合成コホート、外部の MAGMA ファイルへのリンクを追加しました。
