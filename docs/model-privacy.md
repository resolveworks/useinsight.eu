# What the model receives

When you send a message in Research, Insight sends information to the language model endpoint configured in Settings. A hosted provider processes that information outside your computer.

## What a request can include

- Your question, earlier conversation history and instructions for the model, including the collection name when available.
- Filenames, search results and passages read from the collection, including surrounding text that does not appear in the final answer.
- Images from documents when the model supports images and requests a figure.

Insight does not upload the entire collection or search index to the model when you import files. However, the model can request multiple passages and may read a document’s entire extracted text over a series of requests. A citation is not a complete record of everything the provider received.

## Before using sensitive material

Check **Collections → Settings → Language Model**. Verify the provider and base URL, then check the operator’s retention and data-use terms. If your reporting requires keeping content on the device, use an approved local endpoint that does not forward requests, or work in **Files** without sending questions.

## When switching providers

Earlier messages and tool results can travel with a conversation. Start a **New conversation** before asking a different provider a question if you do not want to send the previous history. The new provider can still receive material from the current collection.

Disabling a provider or deleting a conversation locally does not remove any information already sent. See [Language model setup](/language-model/) for the controls.
