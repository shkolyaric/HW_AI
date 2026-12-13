# Источник · L0: S-01

## Область
Nextcloud #64029 и учебный комплект.

## Источник
Снимок сообщения автора issue #64029 от 2026-10-09T10:38:21.815Z. [Снимок](../../demo/sources/issue-snapshot.md), [манифест](../../demo/sources/snapshot-manifest.json), https://github.com/nextcloud/server/issues/64029.

## Фрагменты доказательств

### S-01-symptom
Bug description:

> With S3 primary storage, every chunked upload writes the object to the bucket correctly but records **`size = 0`** in `oc_filecache`.

### S-01-move
Bug description:

> `MOVE` returns **201 Created**, so nothing signals a failure

### S-01-put
Bug description, последний абзац:

> A single (non-chunked) `PUT` records the size correctly. Only the chunked path
> is affected.

### S-01-cause
Root cause:

> On the final `MOVE` of a chunked upload, the caller passes **`$size = 0`**, not `null`. The strict `=== null` check does not match, `fstat()` is never called, and `(int)0` is written to the filecache.

## Поддержанные утверждения
F-01, F-02, F-03 и F-09 — сообщение и объяснение автора.

## Чего не доказывает
Не доказывает независимого воспроизведения или причины.

## Условия обновления
Изменение источника или новый журнал проверки требуют сверки зависимых записей.
