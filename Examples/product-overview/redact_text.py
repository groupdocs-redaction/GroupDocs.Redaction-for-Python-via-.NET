from groupdocs.redaction import Redactor
from groupdocs.redaction.options import SaveOptions
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions

def redact_text():
    # Open the document
    with Redactor("./sample.docx") as redactor:
        # Replace every occurrence of "Emily Johnson" with "[personal]"
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))
        # Rasterize the result to a PDF named sample_redacted.pdf
        save_options = SaveOptions()
        save_options.add_suffix = True
        save_options.rasterize_to_pdf = True
        save_options.redacted_file_suffix = "redacted"
        redactor.save(save_options)

if __name__ == "__main__":
    redact_text()