def validate_image_size(file, max_mb=5):
    if file.size > max_mb * 1024 * 1024:
        raise ValueError("File too large")