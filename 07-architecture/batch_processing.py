import os
"""07-architecture/batch_processing.py — Message Batches API (50% cost reduction)."""
import time
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")


def run_batch(prompts: list[str]) -> dict[str, str]:
    """
    Batches run asynchronously at 50% of standard pricing.
    Use for: classification, extraction, summarization at scale.
    Results arrive in ANY order — always key by custom_id.
    """
    requests = [
        anthropic.types.message_create_params.Request(
            custom_id=f"item-{i}",
            params=anthropic.types.MessageCreateParamsNonStreaming(
                model=MODEL,
                max_tokens=256,
                messages=[{"role": "user", "content": prompt}],
            ),
        )
        for i, prompt in enumerate(prompts)
    ]

    batch = client.messages.batches.create(requests=requests)
    print(f"Batch created: {batch.id}  status={batch.processing_status}")

    # Poll until the batch is done.
    while True:
        batch = client.messages.batches.retrieve(batch.id)
        if batch.processing_status == "ended":
            break
        print(f"  still processing… (request_counts={batch.request_counts})")
        time.sleep(5)

    # Stream results — they arrive in arbitrary order.
    results = {}
    for result in client.messages.batches.results(batch.id):
        if result.result.type == "succeeded":
            results[result.custom_id] = result.result.message.content[0].text
        else:
            results[result.custom_id] = f"ERROR: {result.result.type}"

    return results


if __name__ == "__main__":
    sample_prompts = [
        "Classify as positive/negative/neutral: 'Claude is incredibly fast today!'",
        "Classify as positive/negative/neutral: 'The API returned a 500 error.'",
        "Classify as positive/negative/neutral: 'The documentation was updated.'",
    ]
    output = run_batch(sample_prompts)
    for cid, text in sorted(output.items()):
        print(f"{cid}: {text}")
