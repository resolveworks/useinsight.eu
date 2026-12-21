# Language model setup

Insight needs a language model to answer questions. You can import documents, browse filenames and read extracted text without one.

## Choose where questions go

Decide whether to use a hosted service or a model server you run yourself. Before using a remote service, check [what the model receives](/model-privacy/). The selection applies across collections on this device.

## Connect a provider

1. On **Collections**, choose **Settings**. If **Research** shows **Choose a language model to start researching**, you can also select **Open Settings** there.
2. Under **Language Model**, choose a **Provider**. For example, `openai/openai` uses the OpenAI API.
3. Leave **Base URL** empty to use the provider’s default endpoint. For a custom endpoint or a provider without a default, enter the full base URL supplied by the operator.
4. If the provider requires an **API Key**, enter it. Insight saves this credential in [local settings](/local-data/).
5. Choose a **Model** that your account or server can use, then select **Save**.

![Language Model settings with provider, base URL, API key and model fields](/screenshots/settings.png)

## Test the connection

Saving checks the configuration locally. It does not contact the service to test your credentials. The model list comes from a built-in catalogue, not your account. Try a question on [the fictional bridge minutes](/first-investigation/) before using private material.

If a request fails, check the selected model, credentials and endpoint. For a local server, check that it is running and has the model available.

## Switch or disable a provider

Change the settings and choose **Save**, or choose **Disable** to clear the active configuration. Your existing conversations remain on this device. Continuing an old conversation with a different provider can send its history to the new provider.
