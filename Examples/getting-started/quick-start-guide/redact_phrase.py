from groupdocs.redaction import Redactor
from groupdocs.redaction.options import SaveOptions
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


def redact_phrase():
    with Redactor("sample.docx") as redactor:
        # Replace every occurrence of the name with a label
        result = redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[customer]")))
        print("Status:", result.status.name)

        # Keep the Word format and add a suffix to the file name
        options = SaveOptions()
        options.add_suffix = True
        options.rasterize_to_pdf = False
        options.redacted_file_suffix = "redacted"
        print("Saved to", redactor.save(options))


if __name__ == "__main__":
    redact_phrase()