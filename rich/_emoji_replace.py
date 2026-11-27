import re
from typing import Callable, Match

_ReStringMatch = Match[str]  # regex match object
_ReSubCallable = Callable[[_ReStringMatch], str]  # Callable invoked by re.sub
_EmojiSubMethod = Callable[[_ReSubCallable, str], str]  # Sub method of a compiled re

# Characters that indicate an emoji code is part of a longer colon-delimited
# run, such as an IPv6 address (e.g. the ":100:" in "2001:1458:202:3::100:32").
_HEX_DIGITS_AND_COLON = frozenset("0123456789abcdefABCDEF:")


def _emoji_replace(
    text: str,
    default_variant: str | None = None,
    _emoji_sub: _EmojiSubMethod = re.compile(r"(:(\S*?)(?:(?:\-)(emoji|text))?:)").sub,
) -> str:
    """Replace emoji code in text."""
    from ._emoji_codes import EMOJI

    get_emoji = EMOJI.__getitem__
    variants = {"text": "\ufe0e", "emoji": "\ufe0f"}
    get_variant = variants.get
    default_variant_code = variants.get(default_variant, "") if default_variant else ""

    def do_replace(match: Match[str]) -> str:
        emoji_code, emoji_name, variant = match.groups()
        # Don't emojify inside a colon-delimited run such as an IPv6 address:
        # if the character before the opening ':' or after the closing ':'
        # is a hexadecimal digit or another ':', the code is part of a larger
        # token (e.g. ":100:" in "2001:1458:202:3::100:32"), not an emoji.
        start, end = match.span()
        if start > 0 and text[start - 1] in _HEX_DIGITS_AND_COLON:
            return emoji_code
        if end < len(text) and text[end] in _HEX_DIGITS_AND_COLON:
            return emoji_code
        try:
            return get_emoji(emoji_name.lower()) + get_variant(
                variant, default_variant_code
            )
        except KeyError:
            return emoji_code

    return _emoji_sub(do_replace, text)
