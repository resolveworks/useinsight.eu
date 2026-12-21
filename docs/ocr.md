# Extractions and OCR

Insight saves the text and figures it reads from a document as an extraction. For scans, optical character recognition (OCR) turns images of printed words into searchable text.

## Set defaults for scans

On **Collections**, open **Settings** and scroll to **Optical Character Recognition (OCR)**. These defaults apply to new extractions on this device. Existing files are not reread automatically.

1. Choose an **OCR engine**. **Automatic** tries Tesseract first and then PaddleOCR if needed. You can also choose one engine explicitly.
2. Pick the language of the document. English is the default. Insight does not detect languages automatically. With **Add an OCR language**, add the primary language first or use **Move up** to reorder the list. **PaddleOCR only** takes one language.
3. If scans are sideways, select **Detect page orientation**. This affects reading, not the original file.
4. Choose **Save OCR preferences**.

![OCR preferences with English first and Dutch second in the selected languages](/screenshots/settings-ocr.png)

OCR runs locally. Insight may need an internet connection to download language packs or models on first use.

## Re-extract a document

Open the file, select **Main extraction** and choose **Re-extract…**. Adjust settings for this run and select **Re-extract**. To process several documents, select them in **Files** and use **Re-extract…** above the list.

![Re-extract file dialog with engine, language and orientation options](/screenshots/file-reextract.png)

These choices do not replace the device defaults. Each successful re-extraction becomes the new main version. Give Insight time to update its search index.

## Compare versions

Open the extraction menu again. **Main** marks the version Insight searches. The settings beneath each date show which OCR options you chose. To see whether Insight used OCR and which pages it couldn’t read, check **Text source** at the end of the document in the [reader](/reader/).

![Saved extractions showing the current main version and the initial automatic extraction](/screenshots/file-extractions.png)

Select a previous version to read it. If it is more accurate, choose **Make main**. In a shared collection, the choice of main extraction syncs to colleagues; your device’s OCR defaults do not.
