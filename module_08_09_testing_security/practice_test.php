<?php
declare(strict_types=1);

return [
    'FILE-SIZE-PRACTICE' => static function (): array {
        $content = 'hello again';
        $expected = strlen($content);
        $actual = recordFileSize(0, $content);

        return [$expected, $actual];
    },
];
