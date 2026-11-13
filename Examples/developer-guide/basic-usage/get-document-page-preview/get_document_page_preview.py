from groupdocs.redaction import Redactor
from groupdocs.redaction.options import PreviewOptions


def get_document_page_preview():
    # Return a writable stream for each page the engine renders
    def create_page_stream(page_number):
        return open("preview_page_%d.png" % page_number, "wb")

    with Redactor("./multipage_sample.docx") as redactor:
        options = PreviewOptions(create_page_stream)
        options.width = 480
        options.height = 640
        options.page_numbers = [1]
        options.preview_format = PreviewOptions.PreviewFormats.PNG
        redactor.generate_preview(options)
        print("The preview of page 1 is saved to preview_page_1.png")


if __name__ == "__main__":
    get_document_page_preview()