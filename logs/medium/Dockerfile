FROM alpine:3.23
COPY . .
RUN i=1; while [ $i -le 3000 ]; do echo "шаг 1 строка $i: проверка доставки журнала сборки, кириллица"; i=$((i+1)); done
