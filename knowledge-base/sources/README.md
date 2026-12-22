# sources: the originals as text

`<ID>.md` is an original turned into plain text by `python tools/extract.py`, with numbered paragraphs, so that a passage
can be named as `<ID>¶<n>`. It is never edited by hand; it is made again.

`cards/<ID>.md` is the card of a source (shape: `templates/card.md`): an index of what the source holds, each item with
its paragraph. At the light level a card is written when a source is first used for something that matters. A card never
replaces the source: a reason or a number is always read in the passage itself.
