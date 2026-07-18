from pathlib import Path

from talentforge.core.config import settings
from talentforge.rag.policy_indexer import PolicyIndexer


def main() -> None:
    """
    Reads all HR policy PDFs from the configured directory
    and indexes them into ChromaDB.
    """

    policy_directory = Path(settings.POLICY_DIR)

    if not policy_directory.exists():
        raise FileNotFoundError(f"Policy directory not found: {policy_directory}")

    print("=" * 60)
    print("TalentForge HR Policy Indexer")
    print("=" * 60)

    print(f"\nPolicy Directory : {policy_directory}")

    indexer = PolicyIndexer()

    indexer.index_directory(policy_directory)

    print("\nPolicy indexing completed successfully.")


if __name__ == "__main__":
    main()
