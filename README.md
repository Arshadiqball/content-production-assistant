# Content Production Assistant

A content assistant that keeps a draft inside the channel limit and names the audience in the first line.

Draft a post, newsletter, article, or video script inside that channel's length.

## Features

- Channels are post, newsletter, script, and article.
- Topic and audience are required.
- The body is cut at the channel limit.
- A one-line calendar entry is returned with the draft.

## Quick start

```bash
python content_production_assistant.py
python test_content_production_assistant.py
```

## Example

```python
from content_production_assistant import draft
print(draft({'topic':'Airport parking','audience':'families','point':'Short transfer.'}, 'post')['channel'])
```

## How it fits together

The draft is a starting text, not a published post. The calendar is a single dated prompt so a person can place it on a real schedule.

## Limits

This does not publish to a social network or an email platform.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
