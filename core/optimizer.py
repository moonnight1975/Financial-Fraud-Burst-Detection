# Optimized scan logic
# core/optimizer.py

def optimized_scan(blocks):
    """
    Optimized scheduling (minimal movement).
    Sort block access to reduce head movement.
    """
    accessed_blocks = sorted(range(len(blocks)))
    seek_distance = 0
    current_position = 0

    for block in accessed_blocks:
        seek_distance += abs(block - current_position)
        current_position = block

    return {
        "access_order": accessed_blocks,
        "seek_distance": seek_distance
    }