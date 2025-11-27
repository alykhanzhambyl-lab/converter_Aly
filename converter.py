import aspose.slides as slides
import aspose.pydrawing as drawing
from pathlib import Path

presDir = Path(__file__).resolve().parent
ppt_path = presDir / "presentation" / "Emocionalnyj-intellekt-rukovoditelya.pptx"

with slides.Presentation(str(ppt_path)) as pres:
    pres.save("Emocionalnyj-intellekt-rukovoditelya.pdf", slides.export.SaveFormat.PDF)