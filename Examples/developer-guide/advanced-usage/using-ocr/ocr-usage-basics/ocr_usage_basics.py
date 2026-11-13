from groupdocs.redaction import Redactor
from groupdocs.redaction.integration.ocr import RecognizedImage, TextFragment, TextLine
from groupdocs.redaction.options import LoadOptions, RedactorSettings, SaveOptions
from groupdocs.redaction.options.drawing import Color, Rectangle
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


class FixedResultOcrConnector(object):
    """Reports the line "Customer: Emily Johnson" at the same place in every image."""

    def __init__(self):
        self.images = 0

    def recognize(self, image_stream):
        self.images += 1
        image_bytes = image_stream.read()  # what a real OCR engine would read
        # One fragment per line: its text and the rectangle that covers it, in pixels
        line = TextLine([TextFragment("Customer: Emily Johnson", Rectangle(122, 365, 338, 28))])
        return RecognizedImage([line])


def ocr_usage_basics():
    connector = FixedResultOcrConnector()
    with Redactor("./scan.png", LoadOptions(), RedactorSettings(connector)) as redactor:
        result = redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions(Color.black)))
        print("Images recognized: %d, status: %s" % (connector.images, result.status.name))

        options = SaveOptions()
        options.add_suffix = True
        options.rasterize_to_pdf = False  # keep the PNG format
        result_path = redactor.save(options)
        print("Output saved to " + result_path)


if __name__ == "__main__":
    ocr_usage_basics()