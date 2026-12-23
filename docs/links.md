# Документация использованных сервисов

Все сервисы относятся к Yandex Cloud, регион `ru-central1`.

## Сеть и вход

- [Virtual Private Cloud](https://yandex.cloud/ru/docs/vpc/)
- [Шлюзы VPC и NAT](https://yandex.cloud/ru/docs/vpc/concepts/gateways): выход в интернет из приватных подсетей
- [Группы безопасности](https://yandex.cloud/ru/docs/vpc/concepts/security-groups)
- [Cloud DNS](https://yandex.cloud/ru/docs/dns/)
- [Application Load Balancer](https://yandex.cloud/ru/docs/application-load-balancer/): балансировщик L7, маршрутизация по путям, WebSocket
- [Certificate Manager](https://yandex.cloud/ru/docs/certificate-manager/)
- [Smart Web Security](https://yandex.cloud/ru/docs/smartwebsecurity/): WAF и ограничение частоты запросов
- [Cloud CDN](https://yandex.cloud/ru/docs/cdn/): раздача статики с периферийных узлов

## Вычисления

- [Managed Service for Kubernetes](https://yandex.cloud/ru/docs/managed-kubernetes/): кластер, группы узлов, автомасштабирование
- [Ingress-контроллер Application Load Balancer](https://yandex.cloud/ru/docs/application-load-balancer/tools/k8s-ingress-controller/): связь Ingress в кластере с балансировщиком
- [Container Registry](https://yandex.cloud/ru/docs/container-registry/)
- [Cloud Functions](https://yandex.cloud/ru/docs/functions/): функции по таймеру и по событию бакета

## Данные

- [Managed Service for PostgreSQL](https://yandex.cloud/ru/docs/managed-postgresql/): кластер, реплики, резервные копии и восстановление на точку во времени
- [Managed Service for Valkey](https://yandex.cloud/ru/docs/managed-valkey/): хранилище «ключ-значение», совместимое с Redis (сервис перешёл на Valkey в декабре 2024, прежний адрес документации `managed-redis` также работает)
- [Object Storage](https://yandex.cloud/ru/docs/storage/): бакеты, классы хранения, правила жизненного цикла, версионирование
- [Message Queue](https://yandex.cloud/ru/docs/message-queue/): очереди, таймаут видимости, очередь недоставленных сообщений

## Безопасность и доступ

- [Identity and Access Management](https://yandex.cloud/ru/docs/iam/)
- [Yandex Lockbox](https://yandex.cloud/ru/docs/lockbox/)
- [Key Management Service](https://yandex.cloud/ru/docs/kms/)
- [Audit Trails](https://yandex.cloud/ru/docs/audit-trails/)

## Эксплуатация

- [Monitoring](https://yandex.cloud/ru/docs/monitoring/): метрики платформы, дашборды, правила оповещений
- [Managed Service for Prometheus](https://yandex.cloud/ru/docs/monium/operations/prometheus): приём метрик приложения по Remote Write
- [Cloud Logging](https://yandex.cloud/ru/docs/logging/)

## Автоматизация

- [Terraform в Yandex Cloud](https://yandex.cloud/ru/docs/tutorials/infrastructure-management/terraform-quickstart): начало работы с провайдером
- [Managed Service for GitLab](https://yandex.cloud/ru/docs/managed-gitlab/): репозиторий и конвейеры CI/CD внутри облака

## Внешние по отношению к облаку

- [Prometheus](https://prometheus.io/docs/introduction/overview/)
- [Helm](https://helm.sh/docs/)
- [OpenTelemetry](https://opentelemetry.io/docs/)
- [External Secrets Operator](https://external-secrets.io/latest/): доставка секретов из Lockbox в поды
