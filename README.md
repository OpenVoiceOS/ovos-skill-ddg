# DuckDuckGo
<!-- agent-hint
covers: what the DuckDuckGo skill does, how to install it, what to say to it, and its setting
source: ovos_skill_ddg/__init__.py, ovos_skill_ddg/locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers factual questions with [DuckDuckGo Instant Answers](https://duckduckgo.com/api). [ovos-ddg-plugin](https://github.com/OpenVoiceOS/ovos-ddg-plugin) sends the request and reads the result. The skill sends the words of the question to `api.duckduckgo.com`.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-ddg
```

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The `--prerelease=allow` flag is necessary for two reasons. These pages describe a prerelease of the skill. ovos-ddg-plugin has only prereleases.

The skill needs an internet connection. It needs no API key.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "search duck duck go for Marie Curie" | asks DuckDuckGo about Marie Curie | the DuckDuckGo text, or "I couldn't find an answer on DuckDuckGo." |
| "ask duck duck go when was Albert Einstein born" | asks for one fact about Albert Einstein | the DuckDuckGo text, or "I couldn't find an answer on DuckDuckGo." |
| "look up the Eiffel Tower on duck duck go" | asks DuckDuckGo about the Eiffel Tower | the DuckDuckGo text, or "I couldn't find an answer on DuckDuckGo." |
| "who is Marie Curie" | answers through the common query or fallback path | the DuckDuckGo text, or nothing |
| "what is the Eiffel Tower" | answers through the common query or fallback path | the DuckDuckGo text, or nothing |

The "not found" answer has more than one wording, and the skill picks one. The skill speaks the DuckDuckGo text and does not translate it.

Other languages have their own sentences: "pesquisa no duckduckgo por Isaac Newton" (pt-PT), "cherche Marie Curie sur DuckDuckGo" (fr-FR), "suche bei duckduckgo nach Isaac Newton" (de-DE). [Voice commands](docs/voice-commands.md) has more.

The skill refuses a question that contains a word of its weather list, except in Japanese, Chinese and Thai. It also refuses some questions that contain words such as "play" or "call". [How the skill answers](docs/answers.md#refused-words) lists the words.

## Settings

The settings file is `~/.config/mycroft/skills/ovos-skill-ddg.openvoiceos/settings.json`. Restart OpenVoiceOS after a change.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `keyword_extractor` | `ovos-rake-keyword-extractor` | The plugin that takes a keyword from the sentence when DuckDuckGo has no summary for the question |

The default extractor installs with ovos-ddg-plugin. The plugin reads the key in [`ovos_ddg_plugin/__init__.py`](https://github.com/OpenVoiceOS/ovos-ddg-plugin/blob/dev/ovos_ddg_plugin/__init__.py).

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | the sentences that name DuckDuckGo, and examples by language |
| [How the skill answers](docs/answers.md) | the three answer paths, the refused words, the screen, and the fallback priority |
| [OpenVoiceOS technical manual](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | this skill among the other skills of its group |

## License

[Apache License 2.0](LICENSE)
