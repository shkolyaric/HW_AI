# Источник · L0: S-02

## Область
Nextcloud #64029 и учебный комплект.

## Источник
nextcloud/server, commit `2d5d78171789295eb25a85b9f00150fc55bf1b0f`; [манифест](../../demo/sources/recon-manifest.json) от 2026-10-22.

## Фрагменты доказательств

### S-02-guard
[ObjectStoreStorage.php:492–497](../../demo/sources/upstream/lib/private/Files/ObjectStore/ObjectStoreStorage.php#L492):

> if ($size === null) {
>     $stats = fstat($stream);
>     if (is_array($stats) && isset($stats['size'])) {
>         $size = $stats['size'];

### S-02-count
[ObjectStoreStorage.php:545–553 и 564](../../demo/sources/upstream/lib/private/Files/ObjectStore/ObjectStoreStorage.php#L545):

> $totalWritten = 0;
> $countStream = CountWrapper::wrap($stream, function ($writtenSize) use ($fileId, $size, $exists, &$totalWritten): void {
>     if (is_null($size) && !$exists) {
>         $this->getCache()->update($fileId, [
>             'size' => $writtenSize,
>         ]);
>     }
>     $totalWritten = $writtenSize;
> });
> …
> $stat['size'] = $totalWritten;

## Поддержанные утверждения
F-04 и F-05 — статическое чтение метода writeStream.

## Чего не доказывает
Не доказывает переданный аргумент или итоговое состояние cache в конкретном запуске.

## Условия обновления
Изменение источника или новый журнал проверки требуют сверки зависимых записей.
