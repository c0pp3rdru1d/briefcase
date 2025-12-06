from briefcase.integrations.messages import format_warning


def test_format_warning_basic_body():
    """Body text should be included and framed with banner lines."""
    body = """
        This is a long line that should be wrapped
        onto multiple lines by the helper.
    """

    msg = format_warning(body)

    lines = msg.splitlines()

    # First and last lines should be pure '*' banner lines.
    assert lines[0].strip("*") == ""
    assert lines[-1].strip("*") == ""

    # The core body text should appear somewhere in the message.
    msg_text = "\n".join(lines)
    assert "This is a long line" in msg_text
    assert "wrapped onto multiple lines" in msg_text


def test_format_warning_with_title():
    """When a title is provided, it should appear between banner lines."""
    body = "Body text."
    title = "WARNING: Something happened"

    msg = format_warning(body, title=title)
    lines = msg.splitlines()

    # First line: banner
    assert lines[0].strip("*") == ""

    # Second line: title line, starting with '** ' and containing the title
    assert lines[1].startswith("** ")
    assert title in lines[1]

    # Third line: another banner
    assert lines[2].strip("*") == ""

    # After that, there should be at least one non-empty body line
    # that contains the body text (likely indented).
    body_lines = [
        line
        for line in lines[3:]
        if line.strip() and not set(line.strip()) == {"*"}
    ]
    assert body_lines, "Expected at least one body line"
    # The first body line should contain our text.
    assert "Body text." in body_lines[0]

