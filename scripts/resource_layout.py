"""Map repository resource categories onto stable, previously published Pages paths."""
import json
from pathlib import Path, PurePosixPath

ARCHIVE_PREVIEWS = {
    '.pdf', '.html', '.htm', '.png', '.jpg', '.jpeg', '.gif', '.webp',
    '.svg', '.tex', '.txt', '.md', '.wav', '.css', '.js', '.woff', '.woff2',
}
# Retain the site's existing rule for deciding which items link to previews.
LINKED_PREVIEWS = {'.pdf', '.html', '.htm', '.png', '.jpg', '.jpeg', '.svg', '.tex', '.txt'}
# Only reviewed course files may enter the web archive. GitHub reading guides
# and future working files are excluded, even if their extension is previewable.
PUBLISHED_PATHS = json.loads((Path(__file__).resolve().parents[1] / 'materials/paths.json').read_text())


def pages_file_path(repo_path):
    """Keep stable preview paths, including slide assets and material anchor IDs."""
    return PUBLISHED_PATHS[repo_path]


def is_preview(repo_path):
    return repo_path in PUBLISHED_PATHS and PurePosixPath(repo_path).suffix.lower() in ARCHIVE_PREVIEWS
