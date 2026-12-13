# Подборка замечаний CodeRabbit: route-monitor-operator

Источник: [PR №461](https://github.com/openshift/route-monitor-operator/pull/461). Это подтверждённые опубликованные замечания, но не выборка отклонённых: отметка Resolved или Outdated сама по себе не доказывает отклонение. Статус исправления ниже передан по отметкам CodeRabbit в обсуждении; его ещё следует независимо сопоставить с diff соответствующего коммита.

| № | Ссылка и суть замечания | Путь в момент ревью | Что подтверждено |
|---|---|---|---|
| 1 | [Кодировать label_selector в URL](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2841650816) | `test/e2e/route_monitor_operator_tests.go` | Бот указал исправление `cc18b77`. |
| 2 | [Добавить OIDC-аутентификацию для getRHOBSProbe](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2841650844) | `test/e2e/route_monitor_operator_tests.go` | Бот указал исправления в диапазоне `b8ceddf`–`58faa6a`. |
| 3 | [Проверять обязательные переменные OIDC](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2841650854) | `test/e2e/route_monitor_operator_tests.go` | Бот указал исправление `cc18b77`. |
| 4 | [Объявить параметр шаблона DYNATRACE_ENABLED](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2919801324) | `hack/olm-registry/rmo-config-template.yaml` | Бот указал исправление `deefb40`. |
| 5 | [Исправить регистр переменных окружения в инструкции](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2919919293) | `test/e2e/README.md` | Бот указал исправление `e0ef650`. |
| 6 | [Проверить, является ли issuer URL токен-эндпоинтом](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2848631659) | `test/e2e/route_monitor_operator_tests.go` | Замечание опубликовано; результат не установлен. |
| 7 | [Учитывать MatchExpressions в селекторе Deployment](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2848631675) | `test/e2e/route_monitor_operator_tests.go` | Замечание опубликовано; результат не установлен. |
| 8 | [Считать отсутствующий probe-api-url неполной конфигурацией](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2848631693) | `test/e2e/route_monitor_operator_tests.go` | Замечание опубликовано; результат не установлен. |
| 9 | [Указывать язык блоков кода в Markdown](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2841650792) | `test/e2e/README.md` | Замечание опубликовано; результат не установлен. |
| 10 | [Заменить хрупкую ссылку на номера строк ссылкой на символ](https://github.com/openshift/route-monitor-operator/pull/461#discussion_r2841650810) | `test/e2e/README.md` | Замечание опубликовано; результат не установлен. |

Выборка ограничена одним PR и не является десятью последними отклонёнными замечаниями. Одна из пар (3) и позднее замечание про те же переменные в другом коммите потенциально относятся к одному классу дефектов; они не должны автоматически считаться независимыми случаями. Номера строк в обсуждениях относятся к историческому diff, а не обязательно к текущему дереву. Запуск проекта, тестов и сборки не выполнялся.
