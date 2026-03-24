# Запуск проекта

## Сбилдить образ проекта
```console
sudo docker compose build
```

## Создать копию файла .env из .env.example(обязательно внутри папки ./src!!!)
```console
cp .env.example .env
```
Заполнить его данными, которые пришлю

## В корне проекта запустить контейнеры, указав относительный путь к .env
```console
sudo docker compose --env-file ./src/.env up
```
В логах контенера с приложением будет вывод отчёта

## Очистить базу и выключиь контейнеры
```console
sudo docker compose down -v
```
Или нажав ctrl+c

## Чтобы проверить тесты, нужно ввести следующую команду в корневой папке
```console
pytest ./tests -v
```
