from groupdocs.redaction import Redactor
from groupdocs.redaction.redactions import ExactPhraseRedaction, RegexRedaction, ReplacementOptions
from groupdocs.redaction.options import SaveOptions

def redact_with_options():
    with Redactor("./sample.docx") as redactor:
        # Redact a name and any 2+ digit number sequences
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))
        redactor.apply(RegexRedaction(r"\d{2,}", ReplacementOptions("[number]")))

        # Keep the original DOCX format instead of rasterizing to PDF
        options = SaveOptions()
        options.add_suffix = True
        options.rasterize_to_pdf = False
        options.redacted_file_suffix = "redacted"
        redactor.save(options)

if __name__ == "__main__":
    redact_with_options()