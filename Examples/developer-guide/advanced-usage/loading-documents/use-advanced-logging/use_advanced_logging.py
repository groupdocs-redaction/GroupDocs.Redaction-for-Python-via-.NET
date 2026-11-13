from groupdocs.redaction import Redactor
from groupdocs.redaction.options import LoadOptions, RedactorSettings
from groupdocs.redaction.redactions import DeleteAnnotationRedaction, ExactPhraseRedaction, ReplacementOptions


class CustomLogger(object):
    """Keeps every message, by level."""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.traces = []

    def error(self, message):
        self.errors.append(message)

    def warning(self, message):
        self.warnings.append(message)

    def trace(self, message):
        self.traces.append(message)


def use_advanced_logging():
    logger = CustomLogger()
    with Redactor("./sample.docx", LoadOptions(), RedactorSettings(logger)) as redactor:
        redactor.apply(DeleteAnnotationRedaction())
        redactor.apply(ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[personal]")))
        for message in logger.traces:
            print("trace: " + message)
        if not logger.errors:
            result_path = redactor.save()
            print("No errors. Output saved to " + result_path)
        else:
            print("Not saved, %d error(s): %s" % (len(logger.errors), logger.errors[0]))


if __name__ == "__main__":
    use_advanced_logging()