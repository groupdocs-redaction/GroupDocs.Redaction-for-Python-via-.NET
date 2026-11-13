from groupdocs.redaction import FileType, Redactor
from groupdocs.redaction.options import LoadOptions
from groupdocs.redaction.options.drawing import Color
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


def load_file_with_file_type():
    # The file is a PDF, saved with a .bin extension
    with Redactor("./sample.bin", LoadOptions(FileType.PDF)) as redactor:
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions(Color.chocolate)))
        result_path = redactor.save()
        print("Output saved to " + result_path)


if __name__ == "__main__":
    load_file_with_file_type()