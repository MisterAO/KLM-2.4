from prefect import flow, task, get_run_logger
from prefect.tasks import task_input_hash
import subprocess
from datetime import datetime
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ),
)

from backend.src.services.openrag_service import openrag_service


@task(cache_key_fn=task_input_hash, retries=3, retry_delay_seconds=5)
def ingest_files(file_path: str):
    """Ingest files into LlamaIndex and prepare for OpenRAG indexing"""
    logger = get_run_logger()
    logger.info(f"Starting ingestion for: {file_path}")

    try:
        result = subprocess.run(
            ["python", "-m", "backend.src.mars.ingest", "--path", file_path],
            capture_output=True,
            text=True,
            timeout=300,
        )

        if result.returncode == 0:
            logger.info(f"Successfully ingested: {file_path}")
            return {"status": "success", "path": file_path}
        else:
            logger.error(f"Ingestion failed: {result.stderr}")
            raise Exception(f"Ingestion failed: {result.stderr}")

    except Exception as e:
        logger.error(f"Error during ingestion: {e}")
        raise


@task(retries=2, retry_delay_seconds=10)
def index_with_openrag(lyrics_data: list[dict]):
    """Index lyrics data with OpenRAG into Supabase pgvector"""
    logger = get_run_logger()
    logger.info(f"Indexing {len(lyrics_data)} documents with OpenRAG")

    indexed_count = 0
    errors = []

    for item in lyrics_data:
        try:
            result = openrag_service.index_document(
                content=item["content"],
                metadata={
                    "title": item.get("title", "Unknown"),
                    "artist": item.get("artist", "Unknown"),
                    "album": item.get("album"),
                    "language": item.get("language", "other"),
                    "source": item.get("source", ""),
                },
                document_id=item.get("id"),
            )
            indexed_count += 1
            logger.debug(f"Indexed: {item.get('title', 'Unknown')}")

        except Exception as e:
            error_msg = f"Failed to index {item.get('title', 'Unknown')}: {e}"
            logger.warning(error_msg)
            errors.append(error_msg)

    logger.info(
        f"OpenRAG indexing complete: {indexed_count}/{len(lyrics_data)} indexed"
    )

    return {
        "status": "success" if not errors else "partial",
        "indexed": indexed_count,
        "total": len(lyrics_data),
        "errors": errors,
    }


@task(retries=2, retry_delay_seconds=10)
def generate_project_map():
    """Generate project summary using LlamaIndex"""
    logger = get_run_logger()
    logger.info("Generating project summary with LlamaIndex")

    try:
        result = subprocess.run(
            ["python", "scripts/project_map_generator.py"],
            capture_output=True,
            text=True,
            timeout=60,
        )

        logger.info("Project summary generated")
        return {"status": "success", "generated": True}

    except Exception as e:
        logger.error(f"Summary generation failed: {e}")
        raise


@task(retries=1)
def verify_openrag_index():
    """Verify OpenRAG index is working correctly"""
    logger = get_run_logger()
    logger.info("Verifying OpenRAG index")

    stats = openrag_service.get_stats()
    logger.info(f"OpenRAG stats: {stats}")

    if stats.get("status") == "error":
        logger.warning(f"OpenRAG verification failed: {stats.get('error')}")
        return {"status": "warning", "details": stats}

    return {"status": "success", "stats": stats}


@flow(name="ingestion-pipeline-v23", log_prints=True)
def ingestion_pipeline(file_path: str = "assets/raw_lyrics"):
    """
    Ingest files into the knowledge base using OpenRAG v2.3

    Args:
        file_path: Path to files to ingest
    """
    logger = get_run_logger()
    logger.info(f"Starting v2.3 ingestion pipeline for: {file_path}")

    ingest_result = ingest_files(file_path)

    lyrics_data = []
    lyrics_dir = os.path.join(
        os.path.dirname(
            os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        ),
        file_path,
    )

    if os.path.exists(lyrics_dir):
        import json

        for root, dirs, files in os.walk(lyrics_dir):
            for file in files:
                if file.endswith(".json"):
                    try:
                        with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                            data = json.load(f)
                            data["source"] = os.path.join(root, file)
                            lyrics_data.append(data)
                    except Exception as e:
                        logger.warning(f"Failed to read {file}: {e}")

    if lyrics_data:
        openrag_result = index_with_openrag(lyrics_data)
    else:
        logger.info("No lyrics data found to index")
        openrag_result = {"status": "success", "indexed": 0, "total": 0}

    summary_result = generate_project_map()

    verify_result = verify_openrag_index()

    logger.info("Ingestion pipeline v2.3 completed successfully")

    return {
        "status": "success",
        "ingested": ingest_result,
        "openrag": openrag_result,
        "summary": summary_result,
        "verification": verify_result,
        "timestamp": datetime.now().isoformat(),
    }


if __name__ == "__main__":
    result = ingestion_pipeline()
    print(f"Flow result: {result}")
