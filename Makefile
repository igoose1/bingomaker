grid.png: bingo.py tasks.txt
	uv run bingo.py \
		--title "Бинго в ЮВА" \
		--subtitle "Отмечайте выполненные клетки" \
		--instructions "Цель: заполнить ряд, колонку или диагональ" \
		--output grid.png \
		< tasks.txt

.PHONY: clean
clean:
	rm grid.png
