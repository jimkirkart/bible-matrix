# Shared source library

Every web source used in any part of the project is downloaded in full once and kept here, so that any later analyst can consult it without fetching it again.

Layout: each source is saved under a folder named for its host, then its path, for example
sources/github.com/Clear-Bible/macula-greek/README.md or sources/ccat.sas.upenn.edu/rak/catss.html.
A page with no file name is saved as index.html in the folder of its path.

INDEX.md lists every saved source, one row per address, sorted by address: the full address, the local path, the date and time of download (UTC), the licence or terms where stated, and the analyst who saved it.

Before fetching any web address, look it up in INDEX.md. If it is there, read the local copy. If not, download the full page or file once, save it here, add its row to INDEX.md, and read it from the local copy. Never use a fetch tool that returns a summary in place of the page. A source that cannot be downloaded in full is listed in INDEX.md as "not downloaded", with the reason, and is treated as unread.
