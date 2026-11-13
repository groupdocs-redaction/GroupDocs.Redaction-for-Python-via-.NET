from groupdocs.redaction import Redactor
from groupdocs.redaction.options.drawing import Color
from groupdocs.redaction.redactions import RegexRedaction, ReplacementOptions


def redact_account_numbers():
    with Redactor("sample.pdf") as redactor:
        # Two digits, two digits, then six digits: "12 34 567890"
        pattern = r"\d{2}\s*\d{2}[^\d]*\d{6}"
        result = redactor.apply(RegexRedaction(pattern, ReplacementOptions(Color.black)))
        print("Status:", result.status.name)

        # The default save writes a PDF of page images, from which no text can be recovered
        print("Saved to", redactor.save())


if __name__ == "__main__":
    redact_account_numbers()