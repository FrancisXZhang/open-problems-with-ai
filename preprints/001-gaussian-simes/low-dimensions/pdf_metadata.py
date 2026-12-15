"""Set the public byline in both the PDF information dictionary and XMP."""
from pathlib import Path
import json
import sys
import pikepdf

def publish(source, destination, title, bookmarks):
    author = "Francis Xiatian Zhang"
    with pikepdf.open(source) as pdf:
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta["dc:creator"] = [author]
            meta["dc:title"] = title
        pdf.docinfo["/Author"] = author
        pdf.docinfo["/Title"] = title
        # Chromium only exports destinations for anchors used by an actual link.
        # Attach the outline to those destinations so reflow cannot stale page numbers.
        with pdf.open_outline() as outline:
            outline.root.clear()
            for name, label in bookmarks:
                target = pdf.Root.Dests["/" + name]
                outline.root.append(pikepdf.OutlineItem(label, target))
        pdf.save(destination)

if __name__ == "__main__":
    publish(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4]))
