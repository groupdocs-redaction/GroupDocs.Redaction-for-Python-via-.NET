from groupdocs.redaction import FileType, Redactor
from groupdocs.redaction.options import LoadOptions, SaveOptions
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


def load_stream_with_file_type():
    with open("./sample.docx", "rb") as stream_in:
        with Redactor(stream_in, LoadOptions(FileType.DOCX)) as redactor:
            redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))

            # Save in the original format, to another stream
            options = SaveOptions()
            options.rasterize_to_pdf = False
            with open("./sample_redacted.docx", "wb") as stream_out:
                redactor.save(stream_out, options)
    print("Output saved to sample_redacted.docx")


if __name__ == "__main__":
    load_stream_with_file_type()