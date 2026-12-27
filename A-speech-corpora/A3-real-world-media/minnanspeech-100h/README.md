---
pretty_name: MinnanSpeech-100h
language:
- nan
- zh
license: apache-2.0
task_categories:
- automatic-speech-recognition
- translation
tags:
- hokkien
- southern-min
- speech-translation
- weak-supervision
size_categories:
- 100K<n<1M
configs:
- config_name: default
  data_files:
  - split: preview
    path: preview.parquet
- config_name: index
  data_files:
  - split: all
    path: index.parquet
---

# MinnanSpeech-100h · Hokkien speech to Mandarin text

Train a speech translation model on **100 hours of Hokkien dialogue** or build an independent evaluation set for Hokkien ASR. We paired 121,018 clips from film and television with Mandarin subtitles. The most direct experiment is to fine-tune on these pairs, then compare the original and fine-tuned models on the same unseen episodes.

[Download the v1 ZIP · 9.20 GB](https://huggingface.co/datasets/sssggghhh/MinnanSpeech-100h/resolve/main/MinnanSpeech-100h.zip) · [ModelScope mirror](https://modelscope.cn/datasets/sssggghhh/MinnanSpeech-100h/files) · [GitHub](https://github.com/sssggghhh007/MinnanSpeech-100h) · [SHA-256](MinnanSpeech-100h.zip.sha256)

```bash
hf download sssggghhh/MinnanSpeech-100h MinnanSpeech-100h.zip MinnanSpeech-100h.zip.sha256 split_example.py --repo-type dataset --local-dir .
```

## Try it before downloading the archive

Play a row in **default / preview** and compare the audio with the Mandarin rendering. These 126 examples also occur in the full release. **index / all** lists all 121,018 clips with their paths inside the ZIP. The viewer's index contains text and paths only.

```python
from datasets import load_dataset

repo = "sssggghhh/MinnanSpeech-100h"
rows = load_dataset(repo, "index", split="all")
print(rows[0]["archive_path"], rows[0]["text"])
```

## Train and evaluate

1. **Speech translation.** Extract the ZIP. In `segments.jsonl`, pair each 16 kHz mono FLAC at `audio` with the simplified Mandarin subtitle in `text`. Try a baseline and a fine-tuned run. On held-out speech, have bilingual reviewers check whether names, numbers and negations survive. Report the sample size and error counts.
2. **Hokkien recognition.** Use `asr_a` and `asr_b` as candidate pseudo-labels if appropriate. Set aside unseen episodes before filtering. Ask fluent listeners to transcribe a held-out sample without seeing the candidates, agree on spelling, and report character error rate against those transcripts.
3. **Reproduce a split.** Download [split_example.py](split_example.py) and run `python split_example.py` in the extracted directory. Audio paths are relative to that directory. Only the training manifest includes Mandarin targets.

| Example partition | Episodes | Clips | Hours |
|---|---:|---:|---:|
| Training | 256 | 93,159 | 76.91 |
| Development candidates | 32 | 12,427 | 10.38 |
| Test candidates | 42 | 15,432 | 12.71 |

This optional split groups clips by episode ID. The release has no official split. Check for recurring speakers, recaps and repeated dialogue before evaluating. Sharing an episode split alone does not ensure speaker independence.

## What we verified

We decoded **121,018 of 121,018** FLAC files in the published v1 ZIP. Every file matched its recorded SHA-256 and frame count. The decoded audio totaled 5,760,037,584 frames (100.0006525 hours), with no exact PCM duplicates in the archive.

Mandarin subtitles often paraphrase the dialogue. Verbatim Hokkien evaluation requires a separate reference. Neither ASR outputs nor episode-local speaker labels were manually verified clip by clip. We have no human-validated transcription accuracy or measured fine-tuning gain to report. [Field guide](ANNOTATIONS.md)

## 中文使用说明

欢迎在许可范围内用这 100 小时闽南语对白训练和评测模型。做闽南语语音到普通话字幕的翻译，可以先按集留出测试录音，比较微调前后人名、数字和否定词的翻译。做逐字识别，建议先请熟悉闽南语的人独立听写留出样本，再算字错率。

我们重新解码了全部 121,018 段音频，文件校验值和帧数均与清单一致，包内未发现完全重复的 PCM 音频。普通话字幕多为意译，不能直接用作闽南语逐字真值。两路 ASR 和说话人标签都未经逐条人工核验。

## Reuse and feedback

The maintainers confirm authorization to publish this release. Apache-2.0 applies only to material the maintainers can license. Original media and third-party rights remain with their owners. Voices may be identifiable. Check the permissions for your intended training, evaluation, redistribution or commercial use. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

We welcome training and evaluation reports in [Discussions](https://huggingface.co/datasets/sssggghhh/MinnanSpeech-100h/discussions). Please share the split, annotation method, baseline and result. For an error, a clip ID is enough. Please keep audio and personal information out of comments.
