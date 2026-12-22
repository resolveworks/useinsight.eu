# Language model setup

Insight needs a language model to answer questions. You can import documents, browse filenames and read extracted text without one.

On **Collections**, choose **Settings** and find **Language Model**. You can also choose **Open Settings** when prompted in **Research**. The model you save applies to all collections on this device. Before using a hosted service, check [what the model receives](/model-privacy/).

## Use a ChatGPT or GitHub Copilot subscription

You can sign in with your subscription without entering an API key.

1. Under **Provider**, choose **chatgpt** for ChatGPT or **copilot** for GitHub Copilot.
2. Select **Sign in with chatgpt** or **Sign in with copilot**. Keep Settings open while you sign in.
3. Follow the instructions in your browser. If the page doesn’t open, select **Open browser** in Insight. If Insight shows a code, enter it on the sign-in page.
4. Return to Insight. Once you see **Signed in to chatgpt** or **Signed in to copilot**, choose a **Model** available with your subscription and select **Save**.

![ChatGPT selected in Language Model settings, with Save unavailable until you sign in](/screenshots/settings-sign-in.png)

## Use an API key or a local model server

1. Under **Provider**, choose the service or server you use. For example, choose **openai** for an OpenAI API key or **ollama** for a local Ollama server.
2. Choose a **Model**. If yours isn’t listed, choose **Enter a model name…** and type the exact name your server uses. If you see **Model name** instead of a list, enter it there directly.
3. If Insight asks for an **API endpoint**, enter the address supplied by the server operator. To override a default address, open **Advanced settings**. If **API protocol** appears, leave it on **Automatic** unless the operator specifies a protocol.
4. Enter the **API key** if required, then select **Save**.

![OpenAI settings showing a saved API key and the default API endpoint under Advanced settings](/screenshots/settings.png)

When you see **Saved API key**, leave the field blank to keep it or enter a new key to replace it. Changing the provider, endpoint or protocol clears the key from the form. Check the destination before entering a key again.

## Check the connection

The model list comes from a built-in catalogue, not your account. Saving checks the settings on your device but doesn’t test access to the model. [Ask a question](/questions/) in a collection that contains only material you can share with the provider.

If the request fails, check that your account has access to the model. For a local server, check that it’s running and that the model is installed and supports tool use.

## Switch models, disable Research or sign out

- To switch models, change the settings and select **Save**. If you switch providers, start a **New conversation** to avoid sending earlier messages to the new provider.
- **Disable** clears the saved model configuration, including any API key. It doesn’t sign you out of a subscription.
- To remove a subscription’s [sign-in credentials](/local-data/) from this device, choose that **Provider** and select **Sign out**. If it’s your saved provider, the model stays selected but you’ll need to sign in again to use it.

Your existing conversations stay on this device in all three cases.
