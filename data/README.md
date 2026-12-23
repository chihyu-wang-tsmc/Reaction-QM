# Reaction-QM 資料檔（DFT 部分）

這個資料夾放 Zenodo 資料集裡的 B3LYP-D3/TZVP 部分：199,890 個反應的反應物、產物和過渡態結構與能量，其中 56,718 個含矽。repo 其他檔案是作者的程式碼，原樣保留。

## 還原結構檔

`B3LYPD3_TZVP.h5` 有 2.05 GB，超過 GitHub 單檔 100 MB 的上限，所以用 xz 無損壓縮後切成分割檔。clone 之後先還原，需要約 2.1 GB 的硬碟空間：

```bash
python data/restore.py
```

腳本只用 Python 標準函式庫，會核對 Zenodo 公布的 MD5，不符就不產生檔案。還原後可以用作者的範例查看一個反應（需要 `h5py`）：

```bash
python h5_examples/open_h5_example.py data/B3LYPD3_TZVP.h5 RXN_0000000001
```

## 檔案

| 檔案 | 內容 | 原始大小（bytes） | Zenodo 的 MD5 |
|---|---|---:|---|
| `B3LYPD3_TZVP.h5.xz.part*` | 還原後是 `B3LYPD3_TZVP.h5`：結構、能量、電荷、自旋多重度 | 2,054,981,016 | `2c572a68849e805bc0dbb257a53a1fd2` |
| `B3LYPD3_TZVP_reaction_info.csv` | 全部 199,890 個反應的 SMILES、能障和反應能 | 71,468,002 | `6bbf509808a5193770a2093874fb7ad8` |
| `B3LYP-RXN_train.csv` | 訓練集，159,913 個 | 57,152,608 | `222059ce2ec2585a385518af393ecaae` |
| `B3LYP-RXN_valid.csv` | 驗證集，19,990 個 | 7,158,908 | `0174d304143089c26a93dc89632f5317` |
| `B3LYP-RXN_test.csv` | 測試集，19,987 個 | 7,156,620 | `359332ff1ccb289751ef43bb544f2373` |
| `common_reaction_info.csv` | B3LYP-D3 和 GFN2-xTB 都有的 89,636 個反應，兩種方法的能量對照 | 43,446,786 | `bd117eccd9d98786d4ca60ba6c383cff` |

`SHA256SUMS` 是這個資料夾裡各檔案的 SHA-256，可在 `data/` 裡執行 `sha256sum -c SHA256SUMS` 核對。Zenodo 上的 `reactant_combinations.txt` 和 repo 根目錄那一份相同。

## 沒有收錄

以下檔案請到 [Zenodo](https://zenodo.org/records/18551029) 下載：

| 檔案 | 內容 | 大小 |
|---|---|---:|
| `B3LYPD3_TZVP_IRC.h5` | IRC 路徑 | 9.95 GB |
| `GFN2_xTB.h5` | GFN2-xTB 結構 | 21.11 GB |
| `GFN2-xTB_reaction_info.csv`、`GFN2-RXN_*.csv` | GFN2-xTB 反應清單與資料分割 | 1.71 GB |

`h5_examples/open_h5_irc_example.py` 需要 IRC 檔，只有這個 repo 的資料跑不了。

## 來源與授權

- **資料：** Lee, Kyunghoon; Kang, Sungwoo; Kang, Beomgyu; Son, Won-Joon; Lee, Seungmin; Kim, Dae Sin. *A Comprehensive Dataset of Chemical Reactions Covering Second and Third Row Elements with Million-Scale Quantum Chemical Calculations.* Zenodo, 2026-05-06. https://doi.org/10.5281/zenodo.18551029 。授權是 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。內容沒有修改，只把 HDF5 檔壓縮並切割。
- **論文：** https://doi.org/10.1038/s41597-026-07325-w
- **程式碼：** [Kangbeomgyu/Reaction-QM](https://github.com/Kangbeomgyu/Reaction-QM)，commit `3a553bf`，授權是 BSD 3-Clause（見根目錄的 `LICENSE`）。
