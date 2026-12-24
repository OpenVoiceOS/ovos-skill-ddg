# Voice commands
<!-- agent-hint
covers: the search_duck intent, its sentences, its required words, and the languages
source: ovos_skill_ddg/__init__.py, ovos_skill_ddg/locale/
generated: no
verify: python3 docs/check_examples.py
see: answers.md
-->

This page lists the sentences that ask DuckDuckGo by name. A question that does not name DuckDuckGo takes [another path](answers.md).

## English sentences

The skill has one intent, `search_duck`. `{query}` is the subject of your question.

| Sentence of `search_duck.intent` |
| :--- |
| `search duck duck go for {query}` |
| `duck duck go {query}` |
| `ask duck duck go {query}` |
| `search duckduckgo for {query}` |
| `duckduckgo {query}` |
| `look up {query} on duck duck go` |
| `duck {query}` |

These sentences are templates for the intent engine. The engine decides how close your words must be to a template.

## Required words

The file `search_duck.required` lists words that name the search engine. In English they are `duckduckgo`, `duck duck go` and `duck`. The skill gives these words to the intent service. An intent engine that applies them matches `search_duck` only when the sentence has one of them. ovos-workshop 9.10.0a1 and later read this file.

Every locale has this file, except `ja-JP` and `zh-CN`.

The skill also tells the intent engine to reject a sentence that contains a word of [`weather.voc`](answers.md#refused-words).

## Answers

When DuckDuckGo gives no answer, the skill says one of these lines of `no_answer.dialog`:

- "I couldn't find an answer on DuckDuckGo."
- "Sorry, DuckDuckGo didn't return a result."
- "I didn't find anything on DuckDuckGo for that."

## Languages

The table shows one sentence from each listed locale. Put your subject in place of `{query}`.

| Language | One sentence of the locale |
| :--- | :--- |
| `pt-PT` | `pesquisa no duckduckgo por {query}` |
| `pt-BR` | `pesquise no duck duck go por {query}` |
| `es-CO` | `busca en duckduckgo {query}` |
| `fr-FR` | `cherche {query} sur DuckDuckGo` |
| `it-IT` | `cerca su DuckDuckGo {query}` |
| `de-DE` | `suche bei duckduckgo nach {query}` |
| `nl-NL` | `zoek op DuckDuckGo naar {query}` |
| `da-DK` | `søg på DuckDuckGo efter {query}` |
| `kab` | `nadi ɣef {query} deg duck duck go` |
| `hi-IN` | not supported |
| `bn-IN` | not supported |
| `mwr` | not supported |

The [locale folder](../ovos_skill_ddg/locale) has one folder for each language of the skill.

The `pt-BR`, `eu-ES` and `gl-ES` sentence files have a note that says they are unchecked machine translations.

The [region list of ovos-ddg-plugin](https://github.com/OpenVoiceOS/ovos-ddg-plugin/blob/dev/ovos_ddg_plugin/__init__.py) has no entry for Basque, Galician, Persian or Kabyle, and no region of the list is close enough to them. The skill has sentences for these four languages, but the plugin sends no request to DuckDuckGo for them. This is deliberate: the plugin gives no answer in a [language that no region serves](https://github.com/OpenVoiceOS/ovos-ddg-plugin#supported-locales-ddg-api). The `search_duck` intent says a line of `no_answer.dialog`. On the other two [paths](answers.md#the-three-paths), the skill gives no answer.

---
[Home](index.md) · [Next →](answers.md)
