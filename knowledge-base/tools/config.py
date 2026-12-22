"""The one setting the scripts need: the inbox folder. Edit this line once, when the project is set up.

The inbox is a folder outside this project where new files wait under their own names, as they come from e-mail, a
download, a meeting or the phone. The agent copies them into raw/ with `python tools/deposit.py add`; the inbox itself
is not kept in Git.
"""
INBOX = r"~/dev/inbox/PROJECT-NAME"  # ~ means your user folder
