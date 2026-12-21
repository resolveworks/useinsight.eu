# Research activity

Activity between a question and its answer shows which operations the model requested. Use it to see where Insight looked and what it found.

## Inspect a search

In **Research**, find the activity above an answer. Expand a **Searched** row with the arrow beside it. Check the query, the returned filenames and the match counts. Select a result to inspect the source beside the conversation.

![An expanded search for the contract award with a match in the city council minutes](/screenshots/research-activity.png)

A filename lookup checks document names. A collection search ranks matches in indexed text and may relax the query, so a result need not contain every word. Other steps can show matches within one file, a passage the model read or a figure it requested.

## Check for gaps

A returned file count is not proof that every document was read. Look for coverage messages in the activity and at the top of **Research**. The activity records the search at the time of the answer. A later sync or import does not rerun it.

- If files or names are still arriving, check [sync status](/sync/) and wait for indexing to finish.
- If a file has **Partial search coverage**, only part of its text is indexed. The index covers up to 65,536 token positions per field. You can still [open the full extraction](/reader/).
- If a scan is missing text, check **Text source** and [try OCR again](/ocr/).

## Try another query

A search for “contractor” might miss minutes that name a firm only in a motion to “award the contract”. Ask for that phrase or name the file. Run a fresh question after resolving coverage warnings. An empty result alone does not establish that something never happened.
