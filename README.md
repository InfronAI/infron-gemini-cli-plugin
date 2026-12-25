# Infron for Gemini CLI

Four skills for building applications with [Infron](https://infron.ai/). They help your coding agent choose an API, write integration code and diagnose failed requests. Installation needs no API key and leaves your agent's model provider unchanged.

## Install

Install this [Gemini CLI extension](https://geminicli.com/docs/extensions/reference/) from a terminal with Git available. Review the source and the permissions prompt before confirming.

```sh
gemini extensions install https://github.com/InfronAI/infron-gemini-cli-plugin
gemini extensions list
```

Start a new Gemini CLI session. Use `/skills list` to verify that the four Infron skills are available. Then try this prompt.

> Use the infron-onboard skill to identify which skill handles embeddings. Answer without making a request or reading credentials.

Expect `infron-llm`. The extension provides [agent skills](https://geminicli.com/docs/cli/skills/) only. If you previously copied skills into `.gemini/skills` or `.agents/skills`, check for duplicate names.

### Update or remove

Run `gemini extensions update infron` to update or `gemini extensions uninstall infron` to remove the extension. Restart the CLI after either command.

## Choose a skill

| Skill | Try asking |
| --- | --- |
| `infron-onboard` | Which Infron endpoint fits my model, and how should this service handle a 429? |
| `infron-llm` | Add Responses streaming and a test for a stream that ends early. |
| `infron-media` | Resume an Infron video job by task ID. Never submit the job twice. |
| `infron-search` | Extract these URLs with Tavily and report which pages failed. |

## Make a live request

Only live authenticated calls need an Infron key. Create one for the intended team in [API Keys](https://infron.ai/dashboard/apiKeys). Configure `INFRON_API_KEY` in your server environment or secret manager. Keep the value out of chat, client-side code, logs and Git.

Check the exact model and task suffix in [Models](https://infron.ai/models), then review pricing and [billing](https://infron.ai/dashboard/credits). Live requests can cost credits. A public model listing does not guarantee access for your key.

## Development

Run the offline checks with Python 3.10 or later from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

Use the [Infron API guides](https://infron.ai/docs/overview/connect-an-agent-to-infron) and [documentation index](https://infronai.gitbook.io/docs/llms.txt) when updating examples. The tests check packaged files and request shapes offline. They do not verify live availability.

Use `gemini extensions link .` from a development checkout to try local edits. Check `gemini extensions list` and restart the session after changing skills. Uninstall an existing copy first if it has the same name.

The four skills come from [Infron for Codex 0.2.0](https://github.com/InfronAI/infron-codex-plugin/tree/afaac8106820d5cca10297ae17649d5b9ceb8dab/plugins/infron/skills). This package includes its own copies so installation works independently.

[MIT License](LICENSE)
