import pytest

from rich.emoji import Emoji, NoEmoji

from .render import render


def test_no_emoji():
    with pytest.raises(NoEmoji):
        Emoji("ambivalent_bunny")


def test_str_repr():
    assert str(Emoji("pile_of_poo")) == "💩"
    assert repr(Emoji("pile_of_poo")) == "<emoji 'pile_of_poo'>"


def test_replace():
    assert Emoji.replace("my code is :pile_of_poo:") == "my code is 💩"


def test_replace_ignores_ipv6_addresses():
    # An emoji code inside a colon-delimited run such as an IPv6 address
    # must not be emojified, while a standalone code still is.
    assert Emoji.replace("2001:1458:202:3::100:32") == "2001:1458:202:3::100:32"
    assert Emoji.replace("fe80::100:0") == "fe80::100:0"
    assert Emoji.replace("2001:db8::1") == "2001:db8::1"
    assert Emoji.replace(":100:") == "💯"
    assert Emoji.replace("score :100:!") == "score 💯!"
    assert Emoji.replace("see :100: now") == "see 💯 now"


def test_render():
    render_result = render(Emoji("pile_of_poo"))
    assert render_result == "💩"


def test_variant():
    print(repr(Emoji.replace(":warning:")))
    assert Emoji.replace(":warning:") == "⚠"
    assert Emoji.replace(":warning-text:") == "⚠" + "\ufe0e"
    assert Emoji.replace(":warning-emoji:") == "⚠" + "\ufe0f"
    assert Emoji.replace(":warning-foo:") == ":warning-foo:"


def test_variant_non_default():
    render_result = render(Emoji("warning", variant="emoji"))
    assert render_result == "⚠" + "\ufe0f"
