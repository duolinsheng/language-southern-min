# Southern Min resources for dls-en

Checked on 2026-12-26 against dataset pages, repositories and downloaded files. The freely downloadable resources are in this folder: see [README.md](README.md). For the rest, see [MANUAL-DOWNLOADS.md](MANUAL-DOWNLOADS.md).

**How to read this list**

- Each resource appears once, in one category. Commercial and fee-licensed data is in its own section.
- **†** means the figure comes from a search-engine summary of the source, because the page itself could not be opened. Confirm it before relying on it.
- "Not stated" means the source does not say.
- Accent terms: *Taiwan general* is the mainstream Taiwanese accent (優勢腔). *Quanzhou*, *Zhangzhou* and *Xiamen* are named only where the source names them.
- Access: **Direct** (no login), **Account** (free sign-up), **Approval** (someone reviews the request).

## Contents

- [A. Speech corpora](#a-speech-corpora)
- [B. Dictionaries and lexicons](#b-dictionaries-and-lexicons)
- [C. Historical and academic databases](#c-historical-and-academic-databases)
- [Commercial and fee-licensed datasets](#commercial-and-fee-licensed-datasets)
- [Not usable today](#not-usable-today)
- [Licensing notes for this project](#licensing-notes-for-this-project)

---

## A. Speech corpora

### A1. Read speech

| Resource | Scale | Annotation | Human-verified Southern Min text? | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|---|
| [Common Voice Scripted Speech 28.0, `nan-tw`](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-28.0-2026-12-04.json) | 24.32 h recorded, 21.10 h validated; 32,856 clips; 303 speakers | Prompt text in Han characters, often with romanization in brackets | **Yes, by volunteer vote** that the audio matches the prompt | CC0-1.0 | Taiwan. Only 110 records carry a county tag | Account, via [Mozilla Data Collective](https://mozilladatacollective.com/datasets) | Very short clips (2.7 s average), many of them single words or place names. 62% male, 11% female. Mozilla's page asks users not to re-host the dataset † |
| [Taiwan-Tongues Hokkien sample](https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-hokkien-sample) (Taiwan government) | 28,310 train and 302 test clips; hours not stated | Same as Common Voice | Same as Common Voice | CC0-1.0 | Same as Common Voice | **Direct** | **A repackaged subset of Common Voice 22.0, not extra data.** Do not add its hours to the row above |
| [SuiSiann 0.2.1](https://suisiann-dataset.ithuan.tw/) | 4 h 44 min; 3,467 clips; 1 female speaker | Human text: Han characters plus Tâi-lô | **Yes** (the speaker read prepared text) | Audio CC BY-SA 4.0. **Transcripts: speech synthesis only, and the Han text may not be altered** | Taiwan; sub-accent not stated | **Direct** (2.29 GB) | One voice. The introduction says "about 7 hours", but the site's own statistics say 4:44:02 |
| [TAT-MOE](https://tggl.naer.edu.tw/corpora_applications/new) (Taiwan Ministry of Education) | 208 h; about 400 speakers; 6 microphones recorded at once | Human text: Han-romanized mix, Tâi-lô and POJ | **Yes** ([text corrected twice by hand](https://sites.google.com/nycu.edu.tw/fsw/home/tat-phase-i)) | Custom agreement, not an open license. No transfer to third parties; attribution required; improvements must be given back to the Ministry | Many regions of Taiwan | Approval (signed form; link lasts 7 days). 103 GB full, 17 GB single-mic | Cannot be redistributed in a public repo. The site warns that recordings are not always standard pronunciation |

### A2. Conversational speech

| Resource | Scale | Annotation | Human-verified Southern Min text? | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|---|
| [TAICORP / Tsay corpus](https://talkbank.org/phon/access/Chinese/Taiwanese/Tsay.html) (TalkBank) | About 330 h; 497,426 utterances; 14 children and their caregivers | Human transcript in CHAT format: Han characters plus romanization | **Yes** | [CC BY-NC-SA 4.0](https://talkbank.org/0share/rules.html). **TalkBank bars use in commercial products, LLMs and other AI systems** | Taiwan: Minhsiung, Chiayi County | Account (TalkBank login) | Child speech, unlike adult speech. Media may not be re-hosted without permission |
| [Taiwanese Southern Min Corpus](https://doi.org/10.7939/DVN/10488) (University of Alberta) | 37.6 minutes; 7 interviews; 7,849 words | Human transcript in Embree-style romanization with tone numbers, **English translation** and word-by-word glosses | **Yes** | Custom: free to "bona fide researchers", no commercial gain | Taiwan | **Direct** (RAR and text) | Very small. No Han characters |

### A3. Real-world and media speech

| Resource | Scale | Annotation | Human-verified Southern Min text? | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|---|
| [TaigiSpeech](https://huggingface.co/datasets/TaigiSpeech/TaigiSpeech) | 6.1 h; 3,079 utterances; 21 speakers | Intent label only (8 classes, such as "call for help") | **No transcript** | CC BY 4.0 | Taiwan: 8 cities and counties, listed per speaker | **Direct** | Unscripted replies to imagined scenarios, recorded in quiet rooms. Useful for commands, not for speech recognition |
| [MinnanSpeech-100h](https://huggingface.co/datasets/sssggghhh/MinnanSpeech-100h) | 100.0 h; 121,018 clips | **Mandarin paraphrase** (subtitles) plus two **automatic** transcripts | **No** | Apache-2.0, but only for what the maintainers can license; original media rights stay with their owners | Not stated | **Direct** (9.2 GB) | Film and TV dialogue. Titles not disclosed, so rights cannot be checked |
| [MinSpeech](https://minspeech.github.io/) | 1,778 h labeled and 2,237 h unlabeled (paper) | **Mandarin text** | **No** | CC BY-NC-SA 4.0 on annotations only | Not stated | **Direct** for annotations. **No audio**, only YouTube links | 36 TV programs. Links may be dead, and users must check whether downloading is legal |
| [Teochew-Wild](https://huggingface.co/datasets/teochew-gonghang/teochew_wild) | 18.9 h; 12,500 clips; 20 speakers | Teochew characters, pinyin and IPA | **Yes, per the authors**; still being corrected in October 2026 | CC BY 4.0 | **Other:** Teochew (Chaozhou, Shantou, Chenghai and others) | Approval | Teochew only. Audio taken from online media |
| [Teochew-Open](https://huggingface.co/datasets/szcoolj/Teochew-Open) | 19.70 h, plus a 15-minute evaluation sample | **Mandarin subtitles**; hand-checked only in the sample | **No** | Custom: no commercial use, no redistribution | **Other:** Teochew (Shantou TV news) | Account | The full 792 h corpus is not public |

---

## B. Dictionaries and lexicons

### B1. General dictionaries

The ChhoeTaigi rows are separate CSV files in [one repository](https://github.com/ChhoeTaigi/ChhoeTaigiDatabase). **Each file has its own license.** All of them give both POJ and Tâi-lô, matching the `poj` and `tailo` columns in `minnan_dictionary.csv`. Counts were checked against the files.

| Resource | Entries | Romanization | Accent | Audio | Annotation | License | Access | Limitations |
|---|---|---|---|---|---|---|---|---|
| [MOE Dictionary of Frequently-Used Taiwanese Taigi](https://sutian.moe.edu.tw/und-hani/siongkuantsuguan/) | 29,592 (15,558 main entries) and 17,907 example sentences | Tâi-lô | Taiwan general, plus 10 named localities: Lukang, Sanxia, Taipei, Yilan, Tainan, Kaohsiung, Kinmen, Magong, Hsinchu, Taichung | **Yes:** 22,298 headwords and the example sentences (MP3 or WAV) | Edited by experts; Mandarin definitions and sentence translations | [CC BY-ND 3.0 TW](https://sutian.moe.edu.tw/und-hani/piantsip/pankhuan-singbing/), text and audio | **Direct** (ODS and ZIP) | No derivatives. Locality data covers only 407 words for pronunciation. No English |
| ChhoeTaigi: iTaigi | 19,775 | POJ and Tâi-lô | Taiwan; not specified | No | Crowdsourced; Mandarin glosses | **CC0** | **Direct** | Uneven quality. No English |
| ChhoeTaigi: Taiwanese–Mandarin Online Dictionary | 91,339 | POJ and Tâi-lô | Taiwan; lists alternative readings | No | Compiled by scholars and volunteers; Mandarin equivalents | **CC BY-SA 4.0** | **Direct** | Glosses only, no definitions or examples |
| ChhoeTaigi: Basic Vocabulary for a Beginner (1956) | 5,429 | POJ and Tâi-lô | Taiwan | No | Digitized textbook vocabulary | CC BY-SA 4.0 | **Direct** | Dated vocabulary |
| ChhoeTaigi: Maryknoll Taiwanese–English (1976) | 55,903 | POJ and Tâi-lô | Taiwan | No | **English and Mandarin glosses** | CC BY-NC-SA 3.0 TW | **Direct** | Non-commercial. No separate Taiwanese Han-character column |
| ChhoeTaigi: Embree Taiwanese–English (1973) | 36,800 | POJ and Tâi-lô | Taiwan | No | **English and Mandarin glosses**, part of speech, classifiers | CC BY-NC-SA 3.0 TW | **Direct** | Non-commercial. No separate Taiwanese Han-character column |
| [Wiktionary, extracted by Kaikki](https://kaikki.org/dictionary/Chinese/index.html) | 67,930 entries (58,557 words) with Southern Min readings, from the file for all Chinese varieties | POJ, Tâi-lô and IPA | **Widest:** [the pronunciation module](https://en.wiktionary.org/wiki/Module:nan-pron) covers Xiamen, Quanzhou, Zhangzhou, Taipei, Kaohsiung, Penang, Singapore, the Philippines and more | Few or none; not checked | Volunteer-edited; **English definitions** | CC BY-SA 4.0 | **Direct** (JSONL) | Romanization is partly generated by software. Accent coverage varies by word. The separate "Hokkien" file is mostly redirects |

### B2. Character readings and word lists by locality

| Resource | Entries | Romanization | Accent | Audio | Annotation | License | Access | Limitations |
|---|---|---|---|---|---|---|---|---|
| [MCPDict (漢字音典) tables](https://github.com/osfans/MCPDict/tree/master/tools/tables/output) | Readings: Quanzhou 7,544; Zhangzhou 9,005; Xiamen 5,340; Taipei 9,293 | IPA with tone numbers | **Separate files for Quanzhou, Zhangzhou, Xiamen and Taiwan**; 109 Southern Min points in all | No | Typed in by volunteers from published surveys and dictionaries | MIT on the repository. **Rights to tables copied from published books are unclear** | **Direct** (TSV) | Mostly single characters, not words. No English |
| [Lexibank: beidasinitic](https://github.com/lexibank/beidasinitic) | 905 concepts for each variety | IPA | Xiamen, Chaozhou | No | Expert survey (1964), digitized | **CC BY 4.0** | **Direct** (CSV) | 1950s speech |
| [Lexibank: liusinitic](https://github.com/lexibank/liusinitic) | 203 concepts for each variety | IPA | Xiamen | No | Expert word list (2007) | **CC BY 4.0** | **Direct** (CSV) | Very small |

### B3. Historical dictionaries with full text

| Resource | Entries | Romanization | Accent | Audio | Annotation | License | Access | Limitations |
|---|---|---|---|---|---|---|---|---|
| ChhoeTaigi: Taiwanese–Japanese Dictionary (1932) | 69,515 | POJ and Tâi-lô | Taiwan, early 1930s | No | Definitions translated from Japanese into Taiwanese | CC BY-NC-SA 3.0 TW | **Direct** | Non-commercial. Archaic words |
| ChhoeTaigi: Campbell's Amoy dictionary (1913) | 24,367 | POJ and Tâi-lô | **Xiamen (Amoy)** by title | No | Character dictionary, edited by hand | CC BY-NC-SA 3.0 TW | **Direct** | Non-commercial. Single characters |
| [Douglas, Chinese–English Dictionary of Amoy (1873)](https://github.com/Taiwanese-Corpus/Carstairs-Douglas_1873_chinese-english-dictionary) | 14,142 rows, including Barclay's later supplement | Historical missionary romanization, with tone numbers | **Xiamen (Amoy)** | No | Proofread twice; **English definitions** | **No license on the digitized files** | **Direct** (DOC and CSV) | CSV produced by a conversion script. Ask before reusing |

---

## C. Historical and academic databases

### C1. Text corpora

| Resource | Scale | Annotation | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|
| [Digital Archive for Written Taiwanese](https://github.com/Taiwanese-Corpus/nmtl_2006_dadwt) | 2,167 texts from 1885 on: prose, fiction, drama, verse | Han-romanized mix paired with full romanization; [62,246 of 67,005 segments aligned](https://github.com/Taiwanese-Corpus/hue7jip8) | **None stated** | Not labeled | **Direct** (JSON) | Some segments could not be aligned. Get permission before republishing |
| [iCorpus, Han-character edition](https://github.com/Taiwanese-Corpus/icorpus_ka1_han3-ji7) | [83,544 sentences](https://github.com/Taiwanese-Corpus/hue7jip8) in the original corpus; this edition covers 2008-11 to 2014-03 | Taiwanese translated by a person from Mandarin news; Han characters added by software, then corrected by hand | **CC BY 4.0** | Taiwan | **Direct** | News style translated from Mandarin, not natural speech |
| [Written Taiwanese Syllable and Word Frequency Corpus (2005)](https://github.com/Taiwanese-Corpus/Ungian_2005_guliau-supin) | [193,071 paragraphs](https://github.com/Taiwanese-Corpus/hue7jip8) | Original text: 128,505 mixed, 64,566 fully romanized | **None stated** | Taiwan | **Direct** | Includes modern magazines whose authors hold the rights |
| [IMA Taiwanese literature corpus](https://huggingface.co/datasets/IMA-Taiwan/ima-taiwanese-corpus-merged) | 16.2 MB; many authors | Literary text | "cc" on the parts, with no version or type given | Taiwan | Approval | License too vague to rely on |

### C2. Dictionary metadata

These describe dictionaries. They are not word lists.

| Resource | Scale | Annotation | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|
| [Database of Hokkien Dictionaries and Textbooks](https://zenodo.org/record/2631767) | 121 titles | Compiled by a researcher: author, place, date, publisher, language, transcription method | **CC BY 4.0** | Works from Fujian, Taiwan and Southeast Asia | **Direct** (SQL and spreadsheets) | Bibliography only. Focuses on works before the Second World War |
| [Early Manila Hokkien](https://gams.uni-graz.at/context:emho) | One 17th-century Spanish–Hokkien manuscript | Scholarly transcription, English translation and tone markup (planned) | Not stated; the manuscript images belong to the British Library | **Other:** Manila Hokkien | Website | In progress. No bulk download found |

### C3. GIS

| Resource | Scale | Annotation | License | Accent | Access | Limitations |
|---|---|---|---|---|---|---|
| [MCPDict survey points](https://github.com/osfans/MCPDict/blob/master/tools/info.geojson) | 3,563 points, 109 of them Southern Min: 62 Quanzhou–Zhangzhou, 22 Teochew, the rest mainly Leizhou and Hainan | Volunteer-assigned coordinates, dialect group and source | MIT (repository) | **Quanzhou, Zhangzhou, Xiamen, Taiwan, Penang, Manila** | **Direct** (GeoJSON) | Points only, no dialect boundaries. Coordinates are approximate. Only 4 points in Taiwan |
| [Ang, Southern Min dialect maps chapter (2026)](https://zenodo.org/records/25618452) | One chapter using maps from the *Dialectal Atlas of Southern Min* | Expert | CC BY 4.0 for the chapter; the atlas itself is a separate work | Southern Fujian and Taiwan | **Direct** (PDF) | Maps are pictures, not GIS layers |

No open GIS layer showing Southern Min dialect **boundaries** was found.

---

## Commercial and fee-licensed datasets

Kept separate from the open resources above. Vendor figures are the vendor's own claims.

| Dataset | Type | Scale | Annotation | License and price | Accent | Limitations |
|---|---|---|---|---|---|---|
| [TAT-Vol1 and TAT-Vol2](http://www.aclclp.org.tw/use_mat_c.php) | Read speech | 100 h; 200 speakers; 6 microphones | Human, corrected twice | Per volume: NT$2,000 academic, **NT$20,000 commercial** | Many regions of Taiwan | Paper application by post |
| [TAT-TTS](https://sites.google.com/nycu.edu.tw/fsw/home/tat-tts-corpus) (4 voices) | Studio read speech | About 10 h per voice | Human: Han-romanized mix, Tâi-lô, POJ | Per voice: NT$20,000 academic, **NT$200,000 commercial** | **Zhangzhou-type (M1, F1) and Quanzhou-type (M2, F2)**, as spoken in Taiwan | Four speakers only |
| [Nexdata Minnan conversational speech](https://www.nexdata.ai/datasets/speechrecog) (catalog page) | Conversational | 500 h †; about 1,000 speakers † | Manual transcript, at least 95% sentence accuracy †. Ask whether it is Southern Min or Mandarin text | Commercial; price on request | **Quanzhou, Zhangzhou, Xiamen** † | **May be discontinued:** the page describing it now returns "not found". Ask the vendor |
| [Nexdata Minnan pronunciation dictionary](https://www.nexdata.ai/datasets/51) | Lexicon, no audio | 87,166 words | Pinyin-style spelling with tones | Commercial †; price on request | Not stated | Not Tâi-lô or POJ, so it would need conversion |
| [DataoceanAI Hokkien conversational corpus](https://dataoceanai.com/datasets/asr/hokkien-conversational-speech-recognition-corpus-mobile/) | Conversational | 210 h †; 233 speakers † | 95% word accuracy † | Commercial; price on request | Not stated | Page blocks automated access |
| [LDC2025S02, NIST 2015 language recognition test set](https://catalog.ldc.upenn.edu/LDC2025S02) | Telephone and broadcast | About 867 h across 20 languages †; Min Nan share not stated | Built for language identification | LDC membership or fee † | Not stated | Not meant for speech recognition or teaching |
| [Academia Sinica twASIS2017](https://ticket.apps.sinica.edu.tw/tech/05T-1070518) | Drama, news and talk shows † | About 212 h † | Speech annotations †; type not confirmed | Technology-transfer contract | Taiwan | Terms by negotiation |

---

## Not usable today

| Resource | Problem |
|---|---|
| [WenetSpeech-Min](https://github.com/ASLP-lab/WenetSpeech-Min-Repo) (about 10,000 h) | **Announced but not released.** The linked [dataset](https://huggingface.co/datasets/ASLP-lab/WS-Min) and [benchmark](https://huggingface.co/datasets/ASLP-lab/WS-Min-Bench) pages are empty, with no license. Its training transcripts are automatic; only the 6 h benchmark is hand-verified |
| Hugging Face copies of TAT, such as [`formospeech/tat_asr`](https://huggingface.co/datasets/formospeech/tat_asr) | TAT is distributed under signed agreements. One copy is tagged Apache-2.0, which conflicts with that. Use the official routes above |
| [`formospeech/pts_taigi`](https://huggingface.co/datasets/formospeech/pts_taigi) (60.13 h) and `yttd_taigi_trs` | Approval required; no license stated |
| [`sarahwei/Taiwanese-Minnan-*`](https://huggingface.co/datasets/sarahwei/Taiwanese-Minnan-Example-Sentences) | Copies of the MOE dictionary relabeled CC BY-NC-SA. The Ministry's license is CC BY-ND. Use the original |
| Synthetic speech, such as [`taigi-tts-24k`](https://huggingface.co/datasets/justin0711/taigi-tts-24k) (58.57 h) | Generated by a model, so not evidence of how people speak |
| Academia Sinica Southern Min Archive, NTNU Pe̍h-ōe-jī archive, NTCU Taiwanese sites | Did not respond on the check date. This may be temporary or regional |
| [Chinese Language Resources Protection Project](https://zhongguoyuyan.cn/) | Blocks automated access; terms could not be read |
| NCCU Corpus of Spoken Chinese | Southern Min was planned, but [TalkBank's description](https://talkbank.org/ca/access/TaiwanHakka.html) lists only Mandarin and Hakka † |

---

## Licensing notes for this project

These are practical readings of the license terms, not legal advice.

dls-en is MIT-licensed. MIT covers the project's code. It cannot relicense third-party data, so keep each dataset in its own folder with its own license file.

| License | Resources | In this repository |
|---|---|---|
| CC0 | Common Voice (see its re-hosting note), Taiwan-Tongues sample, iTaigi | Can be bundled |
| CC BY 4.0 | Lexibank, iCorpus, TaigiSpeech, Hokkien dictionary database | Can be bundled with attribution |
| CC BY-SA | Taiwanese–Mandarin Online Dictionary, 1956 vocabulary, Wiktionary, SuiSiann audio | Can be bundled with attribution; adapted versions must stay CC BY-SA |
| CC BY-ND | MOE dictionary | Bundle unmodified only |
| CC BY-NC-SA | Maryknoll, Embree, 1932 and 1913 dictionaries, MinSpeech, TAICORP | Not for commercial use; keep out of anything meant to be freely reusable. TAICORP is also closed to AI systems |
| Custom or none | TAT-MOE, Douglas, written Taiwanese archives, MCPDict book tables | Do not bundle without permission |
