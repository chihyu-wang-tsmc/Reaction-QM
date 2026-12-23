#!/usr/bin/env python3
"""把分割的壓縮檔還原成 B3LYPD3_TZVP.h5，並核對 Zenodo 公布的 MD5。

只用 Python 標準函式庫，Windows、macOS、Linux 都能跑：
    python data/restore.py            # 還原到 data/
    python data/restore.py 輸出資料夾
"""
import glob
import hashlib
import lzma
import os
import sys

NAME = "B3LYPD3_TZVP.h5"
SIZE = 2054981016
MD5 = "2c572a68849e805bc0dbb257a53a1fd2"  # https://zenodo.org/records/18551029

here = os.path.dirname(os.path.abspath(__file__))
parts = sorted(glob.glob(os.path.join(here, NAME + ".xz.part*")))
if not parts:
    sys.exit("找不到分割檔 " + NAME + ".xz.part*")
out_dir = sys.argv[1] if len(sys.argv) > 1 else here
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, NAME)
tmp = out + ".tmp"

decoder = lzma.LZMADecompressor()
digest = hashlib.md5()
size = 0
with open(tmp, "wb") as dst:
    for part in parts:
        print("讀取", os.path.basename(part), flush=True)
        with open(part, "rb") as src:
            while True:
                chunk = src.read(1 << 20)
                if not chunk:
                    break
                data = decoder.decompress(chunk)
                dst.write(data)
                digest.update(data)
                size += len(data)

if not decoder.eof or size != SIZE or digest.hexdigest() != MD5:
    os.remove(tmp)
    sys.exit("還原失敗：大小或 MD5 不符，請確認分割檔都下載完整")
os.replace(tmp, out)
print("完成，MD5 相符：", out)
