---
language:
- nan
pretty_name: Taiwan-Tongues-ASR-CE 台語示範語料
size_categories:
- 10K<n<100K
task_categories:
- automatic-speech-recognition
license: cc0-1.0
tags:
- dginfra
configs:
- config_name: default
  default: true
  data_files:
  - split: train
    path: train/*.tar
  - split: test
    path: test/*.tar
---

# Taiwan-Tongues-ASR-CE-dataset-hokkien-sample

本資料集為【Taiwan-Tongues-ASR-CE 專案】（ASR \= Automatic Speech Recognition，自動語音辨識。後稱本專案）提供之示範語料集之一，來源為 Mozilla Common Voice 22.0 語料集（Mozilla Common Voice 來源連結為：[https\://commonvoice.mozilla.org/zh-TW/datasets](https://commonvoice.mozilla.org/zh-TW/datasets)），本專案從中篩選及整理適用的 nan-tw 語言語料，在此開源並提供給各界訓練語音模型等應用所需，細節如下所述。

本專案秉持社會公益之精神，完整範圍包含基於客服、金融等領域適用之基礎模型、訓練方法、示範語料及推廣應用，旨在降低前述領域所需之 ASR 訓練的門檻，推廣該場域應用端可以藉此訓練出所需的 ASR 語音辨識模型。

承前述，本專案工作內容提供：

1. **基礎 ASR Taiwan-Tongues-ASR-CE 模型**，同步於 Hugging Face 開源（惟該模型之訓練另有資料集，並不基於本示範語料集訓練），此開源模型可提供客服、金融等領域進一步訓練模型之基礎；  
2. **ASR 模型訓練方法及程式**，另於 GitHub 開源，可讓訓練者按圖索驥進行模型訓練工作；  
3. **即為本示範語料集**，藉以作為基於 1\. 與 2\. 之開源模型及開源訓練方法，提供使用者在各自所需之預訓練、監督式微調或者 RLHF 等訓練過程，可藉以試作使用的基本示範測試用途語料。

本資料集之來源為 **CC0-1.0** 授權，本語料集亦採 **CC0-1.0** 授權。

---

## 📂 Dataset 結構

本資料集分為 **Training** 與 **Test** 兩個子集，均以 WebDataset `tar` 檔案形式存放：

* **Training set**  (WebDataset format)

```
train/train-000000.tar
train/train-000001.tar
...
```

* **Test set**  (WebDataset format)

```
test/test-000000.tar
...
```

* **tsv set**

```
train.tsv
test.tsv
...
```

每個 `tar` 內部均包含對應的音檔與標註，方便直接搭配 WebDataset 與 PyTorch / Hugging Face `datasets` 進行訓練與測試。

---

## 🏷️ 資料結構

每筆資料在 `tar` 檔中由三個同名檔案組成：

```
train-000000000.mp3    # 音檔
train-000000000.txt    # 標註文字
train-000000000.json   # 詳細資訊
```

`.json` 欄位說明：

* `sentence`：標註文字（台語漢字，多數句子後附括號羅馬字，例如「食薰（tsia̍h-hun）」；與 `.txt` 相同）  
* `path`：Mozilla Common Voice 原始檔名  
* `sentence_id`：Common Voice 句子編號  
* `client_id`：錄音者匿名代碼  
* `age`、`gender`：錄音者自填之年齡層與性別（可能為空白）  
* `locale`：語言代碼（可能為空白，以 `path` 中的語言代碼為準）  
* `split`：所屬子集（train / test）  
* `audio_ext`：音檔副檔名（`.mp3`）  
* `source`：原始資料來源（Mozilla Common Voice 資料集頁面）  
* `source_record`：原始資料位置（Common Voice Corpus 22.0／語言代碼／原始檔名）  
* `text_license`：文字授權（CC0-1.0）  
* `audio_license`：音檔授權（CC0-1.0）

---

## 🚀 使用方式

1. 推薦方式：WebDataset format

在 Python 中可透過 [webdataset](https://github.com/webdataset/webdataset) 或 Hugging Face `datasets` 載入：

```py
import json
import webdataset as wds

dataset = wds.WebDataset("train/train-{000000..000003}.tar")
for sample in dataset:
    audio_bytes = sample["mp3"]               # 音檔內容
    text = sample["txt"].decode("utf-8")        # 標註文字
    meta = json.loads(sample["json"])           # 詳細資訊
    print(text)
```

或使用 Hugging Face `datasets`：

```py
from datasets import load_dataset

ds = load_dataset("adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien", split="train")
print(ds[0])
```

---

2. 備用方式：TSV metadata

如果不使用 WebDataset，也可以透過 train.tsv / test.tsv 讀取：

```py
import pandas as pd

df = pd.read_csv("train.tsv", sep="\t")
print(df.head())

# 欄位包含：client_id, path, sentence_id, sentence, age, gender, locale, source, source_record, text_license, audio_license
```

建議：使用 WebDataset format，因為能直接搭配深度學習框架進行資料流式載入，同時保留 metadata 結構化資訊。

## 🙌 貢獻與回饋

本資料集開放自由取用，歡迎使用於研究與開發。 若有任何問題或改進建議，請透過 [GitHub Issues](https://github.com/adi-gov-tw/Taiwan-Tongues-ASR-CE/issues) 回饋，或於 Hugging Face 上提交貢獻。

---

## 📜 授權

本資料集依 **CC0 1.0 通用公眾領域貢獻宣告（CC0-1.0）** 釋出，條款全文見本 repo 之 [LICENSE](https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample/blob/main/LICENSE)。

原始錄音與句子取自 Mozilla Common Voice，同樣以 CC0 1.0 釋出。依 Common Voice 之使用要求，使用者不得嘗試識別資料中錄音者的身分。