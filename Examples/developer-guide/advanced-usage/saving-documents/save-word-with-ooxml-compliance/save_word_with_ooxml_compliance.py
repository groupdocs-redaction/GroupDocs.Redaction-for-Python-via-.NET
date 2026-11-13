from groupdocs.redaction import Redactor
from groupdocs.redaction.options import SaveOptions, WordProcessingComplianceLevel
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


def save_word_with_ooxml_compliance():
    with Redactor("./sample.docx") as redactor:
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))

        options = SaveOptions()
        options.add_suffix = True
        options.rasterize_to_pdf = False  # keep the Word format
        options.redacted_file_suffix = "Strict"
        # Without this line the original document's compliance level is kept
        options.wordprocessing_save_options.ooxml_compliance = WordProcessingComplianceLevel.STRICT

        result_path = redactor.save(options)
        print("Output saved to " + result_path)


if __name__ == "__main__":
    save_word_with_ooxml_compliance()