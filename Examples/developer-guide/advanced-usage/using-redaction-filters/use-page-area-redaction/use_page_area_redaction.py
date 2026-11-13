from groupdocs.redaction import Redactor, RedactionStatus
from groupdocs.redaction.options.drawing import Color, Point, Size
from groupdocs.redaction.redactions import (
    PageAreaFilter,
    PageAreaRedaction,
    PageRangeFilter,
    PageSeekOrigin,
    RegionReplacementOptions,
    ReplacementOptions,
)


def use_page_area_redaction():
    with Redactor("./multipage_sample.pdf") as redactor:
        # Text in the area: replaced
        text_options = ReplacementOptions("[redacted]")
        text_options.filters = [
            PageRangeFilter(PageSeekOrigin.END, 0, 1),           # the last page
            PageAreaFilter(Point(306, 0), Size(306, 792)),       # its right half
        ]
        # Images in the area: covered with a box
        image_options = RegionReplacementOptions(Color.chocolate, Size(100, 100))

        result = redactor.apply(PageAreaRedaction("[a-z]+", text_options, image_options))
        if result.status != RedactionStatus.FAILED:
            result_path = redactor.save()
            print("Output saved to " + result_path)


if __name__ == "__main__":
    use_page_area_redaction()