# Data model

The tool has no persistent data. It reads one Markdown file and holds heading records in memory for the duration of a run: each record has a kind (release or category), text and a one-based line number. Nothing is stored, cached or sent anywhere, so no retention or privacy handling applies beyond not logging file contents.
