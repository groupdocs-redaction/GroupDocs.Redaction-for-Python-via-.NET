from groupdocs.redaction import Redactor
from groupdocs.redaction.options import SaveOptions
from groupdocs.redaction.redactions import (
    EraseMetadataRedaction,
    ExactPhraseRedaction,
    MetadataFilters,
    ReplacementOptions,
)


def redact_spreadsheet():
    with Redactor("sample.xlsx") as redactor:
        log = redactor.apply([
            ExactPhraseRedaction("Emily Johnson", ReplacementOptions("[customer]")),
            EraseMetadataRedaction(MetadataFilters.ALL),
        ])
        # One log entry per redaction
        for entry in log.redaction_log:
            print(entry.result.status.name)

        # Keep the Excel format, with the "redacted" suffix
        print("Saved to", redactor.save(SaveOptions(False, "redacted")))


if __name__ == "__main__":
    redact_spreadsheet()