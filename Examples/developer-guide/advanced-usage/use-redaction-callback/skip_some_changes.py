from groupdocs.redaction import Redactor
from groupdocs.redaction.options import LoadOptions, RedactorSettings
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


def skip_some_changes():
    accepted = []

    def accept_first_only(description):
        accepted.append(description.original_text)
        return len(accepted) == 1

    settings = RedactorSettings(callback=accept_first_only)
    with Redactor("./sample.docx", LoadOptions(), settings) as redactor:
        result = redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))
        entry = result.redaction_log[0].result
        print("Matches offered: %d, status: %s (%s)" % (len(accepted), entry.status.name, entry.error_message))
        redactor.save()


if __name__ == "__main__":
    skip_some_changes()