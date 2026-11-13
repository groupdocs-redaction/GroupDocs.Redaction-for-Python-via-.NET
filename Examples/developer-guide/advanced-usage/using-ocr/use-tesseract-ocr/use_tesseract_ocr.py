import io

import pytesseract
from PIL import Image

from groupdocs.redaction import Redactor
from groupdocs.redaction.integration.ocr import RecognizedImage, TextFragment, TextLine
from groupdocs.redaction.options import LoadOptions, RedactorSettings, SaveOptions
from groupdocs.redaction.options.drawing import Color, Rectangle
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


class TesseractOcrConnector(object):
    """Recognizes text with Tesseract and reports each line as one fragment."""

    def recognize(self, image_stream):
        image = Image.open(io.BytesIO(image_stream.read()))
        data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
        lines = {}
        order = []
        for i, word in enumerate(data["text"]):
            if not word.strip():
                continue
            key = (data["block_num"][i], data["par_num"][i], data["line_num"][i])
            if key not in lines:
                lines[key] = []
                order.append(key)
            lines[key].append(i)
        if not order:
            return None
        recognized = []
        for key in order:
            words = lines[key]
            left = min(data["left"][i] for i in words)
            top = min(data["top"][i] for i in words)
            right = max(data["left"][i] + data["width"][i] for i in words)
            bottom = max(data["top"][i] + data["height"][i] for i in words)
            text = " ".join(data["text"][i] for i in words)
            rectangle = Rectangle(left, top, right - left, bottom - top)
            recognized.append(TextLine([TextFragment(text, rectangle)]))
        return RecognizedImage(recognized)


def use_tesseract_ocr():
    settings = RedactorSettings(TesseractOcrConnector())
    with Redactor("./scan.png", LoadOptions(), settings) as redactor:
        result = redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions(Color.black)))
        print("Status: " + result.status.name)

        options = SaveOptions()
        options.add_suffix = True
        options.rasterize_to_pdf = False  # keep the PNG format
        result_path = redactor.save(options)
        print("Output saved to " + result_path)


if __name__ == "__main__":
    use_tesseract_ocr()