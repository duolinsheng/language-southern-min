# Large files

Files over 50 MB are stored in Git LFS. Run `git lfs install` before cloning.

## SuiSiann-0.2.1.tar

Stored in two parts because GitHub limits the size of LFS files. To rebuild it, run this in `A-speech-corpora/A1-read-speech/suisiann-0.2.1/`:

- Linux, macOS or Git Bash: `cat SuiSiann-0.2.1.tar.part1 SuiSiann-0.2.1.tar.part2 > SuiSiann-0.2.1.tar`
- Windows Command Prompt: `copy /b SuiSiann-0.2.1.tar.part1+SuiSiann-0.2.1.tar.part2 SuiSiann-0.2.1.tar`

SHA-256: `81b93030c71149607b11ecef08150f4ccd0c4c80323d657574cd5c47d6199082`

## MinnanSpeech-100h.zip

Not in this repository (9.2 GB). Download it from https://huggingface.co/datasets/sssggghhh/MinnanSpeech-100h into `A-speech-corpora/A3-real-world-media/minnanspeech-100h/`. Its checksum is in `MinnanSpeech-100h.zip.sha256` in that folder.
