# Southern Min data for dls-en

Downloaded on 2026-12-26: 20 resources, 18.2 GB. Folders follow the categories in [southern-min-resources.md](southern-min-resources.md), which describes each resource in detail.

- Each folder has a `SOURCE.md` with the source, version, license and notes.
- Resources that need an account, an approval or payment are **not** here. See [MANUAL-DOWNLOADS.md](MANUAL-DOWNLOADS.md).
- Large audio sets stay in their original archives.

## Reuse levels

| Level | Meaning |
|---|---|
| **Open** | Can be reused, including commercially. Credit the source where the license is CC BY or MIT |
| **Share-alike** | As above, but adapted versions must keep the same license |
| **No derivatives** | Share unmodified only |
| **Non-commercial** | No commercial use |
| **Restricted** | Special terms, or rights that cannot be confirmed. Read `SOURCE.md` before any use |
| **Ask first** | No license given. Get permission before publishing any of it |
| **Mixed** | Differs by file. Read `SOURCE.md` |

**Do not commit this whole folder to the public dls-en repository.** Several sets may not be republished, and many files exceed GitHub's 100 MB limit.

## A. Speech corpora

| Resource | Contents | Size | License | Reuse level |
|---|---|---|---|---|
| [Taiwan-Tongues Hokkien sample](A-speech-corpora/A1-read-speech/taiwan-tongues-hokkien-sample/) | 28,310 training and 302 test clips (MP3) in TAR files, with matching TSV tables | 557 MB | CC0-1.0 | **Open** |
| [SuiSiann 0.2.1](A-speech-corpora/A1-read-speech/suisiann-0.2.1/) | Audio in `SuiSiann-0.2.1.tar` (3,467 WAV clips, 4 h 44 min, not unpacked). Transcripts in `SuiSiann.csv`: Han characters and Tâi-lô | 2.5 GB | Audio CC BY-SA 4.0; transcripts for speech synthesis only, Han text may not be altered | **Restricted** |
| [Taiwanese Southern Min Corpus 1.0](A-speech-corpora/A2-conversational/taiwanese-southern-min-corpus/) | 7 interviews, 37.6 minutes. Transcripts in three versions: A plain, B with English translation, C with word-by-word English glosses. Version D has WAV audio with time-aligned Praat TextGrids | 329 MB | Custom: free to "bona fide researchers", no commercial gain | **Restricted** |
| [TaigiSpeech](A-speech-corpora/A3-real-world-media/taigispeech/) | 3,079 WAV clips in train, val and test, with intent labels and speaker profiles | 2.1 GB | CC BY 4.0 | **Open** |
| [MinnanSpeech-100h](A-speech-corpora/A3-real-world-media/minnanspeech-100h/) | Audio in `MinnanSpeech-100h.zip` (121,018 FLAC clips, not unpacked). Text tables unpacked into `metadata/` | 9.5 GB | Apache-2.0 for the maintainers' own material only | **Restricted** |
| [MinSpeech annotations](A-speech-corpora/A3-real-world-media/minspeech-annotations/) | Mandarin transcripts and clip lists in `resource/label/data/`; YouTube IDs for 2,350 labeled and 6,431 unlabeled videos | 262 MB | CC BY-NC-SA 4.0 (annotations) | **Non-commercial** |

## B. Dictionaries and lexicons

| Resource | Contents | Size | License | Reuse level |
|---|---|---|---|---|
| [MOE Dictionary of Frequently-Used Taiwanese Taigi](B-dictionaries/B1-general/moe-taigi-dictionary/) | `kautian.ods` (29,592 entries), `sutiau-mp3.zip` (22,298 headword recordings), `leku-mp3.zip` (17,907 sentence recordings) | 838 MB | CC BY-ND 3.0 TW | **No derivatives** |
| [ChhoeTaigi: modern dictionaries](B-dictionaries/B1-general/chhoetaigi/) | Five CSV files: iTaigi (19,775), Taiwanese–Mandarin Online (91,339), 1956 vocabulary (5,429), Maryknoll (55,903), Embree (36,800) | 26 MB | Differs by file, see notes | **Mixed** |
| [Wiktionary, extracted by Kaikki](B-dictionaries/B1-general/wiktionary-kaikki/) | `southern-min-subset.jsonl`: 67,930 entries with Southern Min readings (58,557 words). `kaikki.org-dictionary-Chinese.jsonl`: the original file, all Chinese varieties | 1.9 GB | CC BY-SA 4.0 | **Share-alike** |
| [MCPDict tables for Southern Min](B-dictionaries/B2-readings-by-locality/mcpdict-southern-min/) | 109 TSV files in `readings/`, one per locality; 424,540 readings in IPA | 6 MB | MIT on the repository; rights to tables copied from books unclear | **Restricted** |
| [Lexibank beidasinitic](B-dictionaries/B2-readings-by-locality/lexibank-beidasinitic/) | Word lists in `cldf/forms.csv`: 1,078 Xiamen and 1,026 Chaozhou forms | 7 MB | CC BY 4.0 | **Open** |
| [Lexibank liusinitic](B-dictionaries/B2-readings-by-locality/lexibank-liusinitic/) | Word lists in `cldf/forms.csv`: 211 Xiamen forms | 3 MB | CC BY 4.0 | **Open** |
| [ChhoeTaigi: historical dictionaries](B-dictionaries/B3-historical/chhoetaigi-historical/) | Two CSV files: Taiwanese–Japanese Dictionary of 1932 (69,515) and Campbell's Amoy dictionary of 1913 (24,367) | 20 MB | CC BY-NC-SA 3.0 TW | **Non-commercial** |
| [Douglas, Chinese–English Dictionary of Amoy (1873)](B-dictionaries/B3-historical/douglas-1873/) | One CSV with 14,142 rows, plus the proofread DOC files it was made from | 35 MB | None stated on the digitized files | **Ask first** |

## C. Historical and academic databases

| Resource | Contents | Size | License | Reuse level |
|---|---|---|---|---|
| [Digital Archive for Written Taiwanese](C-historical-academic/C1-text-corpora/written-taiwanese-archive/) | `nmtl.json` (2,167 texts, paired scripts) and the original text files | 73 MB | None stated | **Ask first** |
| [iCorpus, Han-character edition](C-historical-academic/C1-text-corpora/icorpus-hanji/) | Parallel Mandarin and Taiwanese news text in `語料/` | 22 MB | CC BY 4.0 | **Open** |
| [Written Taiwanese Syllable and Word Frequency Corpus (2005)](C-historical-academic/C1-text-corpora/ungian-2005-frequency-corpus/) | About 10,000 text files: originals and converted versions | 77 MB | None stated | **Ask first** |
| [Database of Hokkien Dictionaries and Textbooks](C-historical-academic/C2-dictionary-metadata/hokkien-dictionaries-database/) | SQL file, and a ZIP with the same data as spreadsheets plus a report | 163 KB | CC BY 4.0 | **Open** |
| [MCPDict survey points](C-historical-academic/C3-gis/mcpdict-survey-points/) | `info.geojson`: 3,563 points | 2 MB | MIT (repository) | **Open** |
| [Ang, Southern Min dialect maps chapter](C-historical-academic/C3-gis/ang-2026-dialect-maps/) | One PDF | 4 MB | CC BY 4.0 (chapter) | **Open** |
