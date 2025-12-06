from __future__ import annotations

import textwrap


def format_warning(
    body: str,
    *,
    title: str | None = None,
    width: int = 75,
) -> str:
    """
    Format a warning message with a title banner and wrapped body text.

    Parameters
    ----------
    body:
        The main body text of the warning. Indentation will be stripped and
        lines will be wrapped to `width`.
    title:
        Optional short title string that will be placed between two asterisk
        banners.
    width:
        Maximum width of wrapped lines (excluding the final star frame).

    Returns
    -------
    str
        A formatted warning message resembling the existing Briefcase style.
    """

    # Clean indentation
    clean_body = textwrap.dedent(body).strip()

    # Wrap body text to the given width
    wrapped_body = textwrap.fill(clean_body, width=width)

    # Build the banner width
    banner_line = "*" * (width + 7)  # matches the visual width pattern

    lines = [banner_line]

    # Optional title row
    if title:
        # Pad the title to fit inside ** TITLE **
        title_text = f"** {title} ".ljust(width + 5) + "**"
        lines.append(title_text)
        lines.append(banner_line)

    # Add wrapped body with 4-space indent
    for line in wrapped_body.splitlines():
        lines.append("    " + line)

    # Footer banner
    lines.append("")
    lines.append(banner_line)

    # Final newline for compatibility with existing triple-quoted blocks
    return "\n".join(lines) + "\n"

