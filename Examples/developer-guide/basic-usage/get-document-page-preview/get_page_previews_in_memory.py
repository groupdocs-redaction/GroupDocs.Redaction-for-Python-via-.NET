import io

from groupdocs.redaction import Redactor
from groupdocs.redaction.options import PreviewOptions


def get_page_previews_in_memory():
    def create_page_stream(page_number):
        return io.BytesIO()

    def release_page_stream(page_number, stream):
        # The stream is closed and filled: keep, upload or inspect the image
        print("Page %d: %d bytes of JPEG" % (page_number, len(stream.getvalue())))

    with Redactor("./multipage_sample.docx") as redactor:
        options = PreviewOptions(create_page_stream, release_page_stream)
        options.width = 300
        options.height = 400
        options.page_numbers = [1, 2, 3]
        options.preview_format = PreviewOptions.PreviewFormats.JPEG
        redactor.generate_preview(options)


if __name__ == "__main__":
    get_page_previews_in_memory()