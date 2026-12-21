# Importing files and folders

Importing makes a copy of each file in the collection. Editing a file in its original folder later does not change the copy in Insight.

## Add documents

1. Open a collection and choose the **Files** tab. If you are in **Trash**, switch back to **Files**.
2. Choose **Add files** to pick individual files or **Add folders** to import the contents of folders and their subfolders. You can select more than one.
3. Confirm your selection in the system file picker. Insight reads the files and lists them together by filename, without recreating the folder tree.

![The empty Files tab with Add folders and Add files at the top right](/screenshots/files-empty.png)

Folder import runs once. It does not watch for changes. If you import an updated document, the new contents can appear alongside the old version under the same name.

## What can I import?

Examples include PDFs, Word documents, Excel spreadsheets, PowerPoint presentations, plain text, Markdown, CSV, HTML and images such as PNG, JPEG and TIFF. The extension alone does not determine whether Insight can read the file. For scans, check your [OCR languages](/ocr/) before starting a large import.

## Wait for searchable text

The **Importing files** bar shows progress through the batch. You can browse files as they arrive. Indexing happens separately, so a file can appear in **Files** before **Research** can find passages in it.

![Import progress with four of eight bridge documents processed](/screenshots/files-importing.png)

## If a file is missing

- Look under **Import failures** for a filename and reason. Other files can still succeed. Correct the problem and import the failed file again.
- Check [Trash](/manage-files/). Insight skips identical file contents already in the collection, even under a different name or in Trash. Importing again will not restore a trashed file.
- If a folder could not be opened, check your permission to read it and its subfolders, then try selecting individual files.

![An import failure reporting permission denied for Environmental assessment.pdf](/screenshots/files-import-failure.png)
