# How the skill answers
<!-- agent-hint
covers: the three answer paths, the answer text, the refused words, the screen, and the fallback priority
source: ovos_skill_ddg/__init__.py, ovos_skill_ddg/locale/en-US/
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page says when the skill answers, what it sends to DuckDuckGo, and what it shows.

```mermaid
flowchart LR
    U[Your sentence] --> A[search_duck intent]
    U --> B[Common query]
    U --> C[Fallback]
    A --> P[ovos-ddg-plugin]
    B --> P
    C --> P
    P --> D[api.duckduckgo.com]
```

## The three paths

| Path | When it runs | When DuckDuckGo has no answer |
| :--- | :--- | :--- |
| `search_duck` intent | your sentence names DuckDuckGo, see [Voice commands](voice-commands.md) | the skill says a line of `no_answer.dialog` |
| Common query | the common query pipeline asks the skills for an answer to a question | the skill offers no answer |
| Fallback, priority 90 | no earlier stage of the pipeline matched the sentence | the skill says nothing |

The default `intents.pipeline` list of `mycroft.conf` does not contain `ovos-common-query-pipeline-plugin`. [ovos-common-query-pipeline-plugin](https://github.com/OpenVoiceOS/ovos-common-query-pipeline-plugin) picks the best answer of all the skills. To use the common query path, add it to the list before `ovos-fallback-pipeline-plugin-medium`. When it is after that entry, the fallback path of this skill takes the sentence first.

The skill accepts a sentence on the fallback path before it asks DuckDuckGo. When DuckDuckGo then has no answer, the pipeline stops at this skill. No other fallback skill gets the sentence, and you hear nothing ([issue #192](https://github.com/OpenVoiceOS/ovos-skill-ddg/issues/192)).

## The answer text

The skill asks the plugin for one answer. The plugin gives one of these:

- A field of the DuckDuckGo infobox, for a question about one fact, such as a birth date. The plugin has its own [sentences for these facts](https://github.com/OpenVoiceOS/ovos-ddg-plugin/tree/dev/ovos_ddg_plugin/locale), in fewer languages than this skill.
- The first sentence of the DuckDuckGo summary.

When DuckDuckGo has no summary for the text that the plugin sends, the plugin takes a keyword from that text and asks again. The `keyword_extractor` [setting](../README.md#settings) selects the plugin for this step.

The fallback and common query paths give the whole sentence to the plugin. The plugin sends the sentence, or the subject that it takes from the sentence, to DuckDuckGo. The fallback path does this for each sentence that reaches it, unless the sentence has a refused word.

## Refused words

The common query and fallback paths refuse a sentence that contains a word of `weather.voc` or `misc_blacklist.voc`. The match is on whole words, in any letter case. The `search_duck` intent refuses only the words of `weather.voc`.

The English lists are:

| File | Words |
| :--- | :--- |
| `weather.voc` | weather, forecast, temperature, rain, snow, sunny, cloudy, humidity, wind |
| `misc_blacklist.voc` | weather, forecast, remind me, reminder, alarm, timer, play music, play, volume, call |

The match does not read the meaning of the sentence. A question about the volume of a sphere has the word "volume", so these two paths do not answer it ([issue #193](https://github.com/OpenVoiceOS/ovos-skill-ddg/issues/193)). Each language has its own lists in the [locale folder](../ovos_skill_ddg/locale). Japanese, Chinese and Thai put no space between words. In a sentence of these languages, the common query and fallback paths usually do not find a refused word. They send the sentence to DuckDuckGo ([issue #849](https://github.com/OpenVoiceOS/ovos-workshop/issues/849)).

## Screen

On a device with a screen, the skill shows an image with its answer. The `search_duck` intent shows the image also when there is no answer. The image is the one that DuckDuckGo returns for your question. When there is no image, the skill shows its own logo.

The skill sends the image with the session of the user who asks. The GUI service uses that session to select the screen. ovos-gui releases before 1.6.0a1 do not read the session. They show the image of a satellite user on the screen of the local device.

## Fallback priority

The skill registers its fallback handler with priority 90. ovos-core runs this priority in the `ovos-fallback-pipeline-plugin-medium` stage. You can change the priority in `mycroft.conf`:

```json
{
  "skills": {
    "fallbacks": {
      "fallback_priorities": {
        "ovos-skill-ddg.openvoiceos": 95
      }
    }
  }
}
```

A value from 91 to 101 moves the skill to the `ovos-fallback-pipeline-plugin-low` stage. A lower number runs earlier.

---
[← Prev](voice-commands.md) · [Home](index.md)
