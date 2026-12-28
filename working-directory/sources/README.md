# Shared source library

Every web source used in any part of the project is downloaded in full once and kept in the shared project files at `/mnt/project-files/sources/`, so that any later analyst can consult it without fetching it again. The copies are kept outside this repository and are never committed to it, because many of them are copyrighted. Openly licensed editions of the biblical texts used by the matrix are kept in this folder under `texts/`.

The library is organised by address: each source is saved under a folder named for its host, then its path (for example `sources/biblehub.com/greek/3056.htm`). A page with no file name is saved as `index.html` in the folder of its path. A GitHub repository is kept as a git clone, in a folder named for the repository with `.clone` at the end.

`/mnt/project-files/sources/INDEX.md` lists every saved source, one row per address: the full address, the local path, the date and time of download (UTC), the licence or terms where stated, and who saved it.

Before fetching any web address, look it up in that index. If it is there, read the local copy. If not, download the full page or file once, save it in the library, add its row to the index, and read it from the local copy. Never use a fetch tool that returns a summary in place of the page. A source that cannot be downloaded in full is listed in the index as not downloaded, with the reason, and is treated as unread: nothing is said about it beyond what has been read.
