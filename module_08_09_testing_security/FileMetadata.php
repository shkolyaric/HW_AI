<?php
declare(strict_types=1);

// Teaching model of the metadata symptom reported in Nextcloud #64029.
function recordFileSize(?int $reportedSize, string $storedFile): int
{
    if ($reportedSize === null || $reportedSize === 0) {
        return strlen($storedFile);
    }

    return $reportedSize;
}
