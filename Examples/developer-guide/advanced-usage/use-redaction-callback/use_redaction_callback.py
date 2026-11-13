from groupdocs.redaction import Redactor
from groupdocs.redaction.options import LoadOptions, RedactorSettings
from groupdocs.redaction.redactions import ExactPhraseRedaction, ReplacementOptions


class RedactionDump(object):
    def accept_redaction(self, description):
        print("%s redaction, %s action, item %s." % (
            description.redaction_type.name, description.action_type.name, description.original_text))
        if description.replacement is not None:
            print("Text %s is replaced with %s." % (
                description.replacement.original_text, description.replacement.replacement))
        # Return False here to skip this change
        return True


def use_redaction_callback():
    settings = RedactorSettings(RedactionDump())
    with Redactor("./sample.docx", LoadOptions(), settings) as redactor:
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))
        result_path = redactor.save()
        print("Document redacted. Output saved to " + result_path)


if __name__ == "__main__":
    use_redaction_callback()